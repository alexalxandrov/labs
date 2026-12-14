from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

import fitz
from PIL import Image
from docx import Document

ROOT = Path(__file__).resolve().parents[2]
LAB_ROOT = ROOT / "2"
REPORTS = LAB_ROOT / "reports"
CAPTURE_DIR = REPORTS / "screenshots" / "actual"
MANIFEST = REPORTS / "captures_manifest.json"
PACKAGE = LAB_ROOT / "Пакет_для_сдачи_вариант15.zip"
DOCX_PACKAGE = LAB_ROOT / "Отчеты_DOCX_вариант15.zip"

LABS = [1, 3, 4, 5, 6, 7, 8, 9]
REQUIRED_HEADINGS = [
    "Цель работы",
    "Общее и индивидуальное задание",
    "Формализация",
    "Схемы алгоритмов",
    "Программный код",
    "Результаты выполнения",
    "Доказательство правильности",
    "Заключение",
]
FORBIDDEN_TEXT = [
    "|z| > 0.1",
    "3050.235963",
    "3050.24",
    "5*i<n",
    "5*i < n",
    "Актуализация результатов",
    "Скриншоты GitVerse не подменялись",
    "скриншоты GitVerse не предоставлены",
    "не имитировались",
]


def fail(message):
    raise SystemExit("ПРЕДСДАТОЧНАЯ ПРОВЕРКА НЕ ПРОЙДЕНА: " + message)


def contains_cpp_comment(source):
    state = "code"
    index = 0
    while index < len(source):
        char = source[index]
        next_char = source[index + 1] if index + 1 < len(source) else ""
        if state == "code":
            if char == '"' :
                state = "string"
            elif char == "'":
                state = "character"
            elif char == "/" and next_char in ("/", "*"):
                return True
        elif state in ("string", "character"):
            if char == "\\":
                index += 1
            elif (state == "string" and char == '"') or (state == "character" and char == "'"):
                state = "code"
        index += 1
    return False


def check_source_code():
    source_files = sorted((LAB_ROOT).glob("Lab*/**/*.cpp"))
    if not source_files:
        fail("не найдены исходники C++")
    for path in source_files:
        text = path.read_text(encoding="utf-8")
        if contains_cpp_comment(text):
            fail(f"в исходнике обнаружен комментарий: {path.relative_to(ROOT)}")
        if "#include <windows.h>" in text:
            if not re.search(r"#ifdef\s+win32\s*\n\s*#include\s*<windows\.h>", text):
                fail(f"windows.h не защищён условной компиляцией: {path.relative_to(ROOT)}")
    for path in sorted((LAB_ROOT).glob("Lab*/main.cpp")):
        if "QtCreator" in path.as_posix():
            continue
        text = path.read_text(encoding="utf-8")
        if 'system("pause")' not in text:
            fail(f"нет Windows-паузы: {path.relative_to(ROOT)}")
        if "нажмите любую клавишу для завершения программы" not in text or "std::cin" not in text:
            fail(f"нет кроссплатформенного ожидания ввода: {path.relative_to(ROOT)}")
    qt = (LAB_ROOT / "Lab1" / "QtCreator" / "main.cpp").read_text(encoding="utf-8")
    if "БКС-2604" not in qt or "БКС2601-04" in qt:
        fail("группа в Qt-приложении отличается от титульных листов")
    lab1 = (LAB_ROOT / "Lab1" / "main.cpp").read_text(encoding="utf-8")
    if "БКС-2604" not in lab1 or "БКС2601-04" in lab1:
        fail("группа в консольном приложении ЛР1 не совпадает с титульным листом")

    array_code = (LAB_ROOT / "Lab9" / "ArrayFunctions.cpp").read_text(encoding="utf-8")
    array_io = (LAB_ROOT / "Lab9" / "InputOutput.cpp").read_text(encoding="utf-8")
    fill_start = array_code.find("void FillArray")
    analyze_start = array_code.find("void AnalyzeArray")
    fill = array_code[fill_start:analyze_start]
    if "std::rand()" not in fill or "RAND_MAX" not in fill or "%" in array_code + array_io:
        fail("ЛР9 должен формировать и печатать массив без операции остатка %")

    regular_loop = (LAB_ROOT / "Lab7" / "Part1" / "Calc.cpp").read_text(encoding="utf-8")
    if "return x + 1.0 / x;" not in regular_loop:
        fail("формула ЛР7, часть 1 отличается от варианта 15")

    grid_code = (LAB_ROOT / "Lab7" / "Part2" / "Calc.cpp").read_text(encoding="utf-8")
    if "if (z > 0.1)" not in grid_code or "fabs(z)" in grid_code or "abs(z)" in grid_code:
        fail("ЛР7, часть 2 должна проверять строго z > 0.1")

    lab6 = (LAB_ROOT / "Lab6" / "Part2_Function" / "functions.cpp").read_text(encoding="utf-8")
    for required in ["a * std::sin(x) + b * std::cos(x)", "std::exp(x)", "std::pow(a, x)", "std::log(x)"]:
        if required not in lab6:
            fail("в кусочной функции ЛР6 отсутствует выражение: " + required)
    print(f"Исходники проверены: {len(source_files)} файлов.")


def check_manifest_and_images():
    if not MANIFEST.exists():
        fail("отсутствует манифест контрольных снимков")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if len(manifest) < 45:
        fail(f"слишком мало контрольных снимков в манифесте: {len(manifest)}")

    per_lab = {lab: 0 for lab in LABS}
    for record in manifest:
        if record.get("capture_mode") != "full-desktop-and-real-window":
            fail("в манифесте найден не настоящий снимок окна: " + record.get("label", ""))
        window_path = ROOT / record["image"]
        desktop_name = record.get("desktop_image")
        if not desktop_name:
            fail("нет отдельного снимка рабочего стола: " + record.get("label", ""))
        desktop_path = ROOT / desktop_name

        if record.get("program") == "Qt Creator":
            window_limits = (1000, 200, 150)
        else:
            window_limits = (10000, 700, 300)

        for image_path, minimum_size, minimum_width, minimum_height in [
            (desktop_path, 20000, 1280, 720),
            (window_path, *window_limits),
        ]:
            if not image_path.exists() or image_path.stat().st_size < minimum_size:
                fail("отсутствует или слишком мал снимок: " + str(image_path.relative_to(ROOT)))
            try:
                with Image.open(image_path) as img:
                    img.verify()
                with Image.open(image_path) as img:
                    if img.width < minimum_width or img.height < minimum_height:
                        fail(
                            f"неверный размер снимка {image_path.name}: "
                            f"{img.width}x{img.height}"
                        )
            except Exception as exc:
                fail(f"повреждён PNG {image_path.name}: {exc}")

        if record["lab"] in per_lab:
            per_lab[record["lab"]] += 1

    expected = {1: 3, 3: 3, 4: 15, 5: 1, 6: 14, 7: 5, 8: 5, 9: 6}
    for lab, count in expected.items():
        if per_lab[lab] < count:
            fail(f"для ЛР{lab} мало контрольных результатов: {per_lab[lab]} вместо {count} минимум")

    screenshots = list(CAPTURE_DIR.glob("*.png"))
    if len(screenshots) < 2 * len(manifest):
        fail("для каждого результата должны быть сохранены снимок рабочего стола и снимок окна")
    print(f"Снимки проверены: {len(screenshots)} PNG; результатов: {len(manifest)}; распределение: {per_lab}.")


def check_pdfs():
    preview_dir = REPORTS / "validation-previews"
    preview_dir.mkdir(parents=True, exist_ok=True)
    for old_image in preview_dir.glob("*.png"):
        old_image.unlink()

    for lab in LABS:
        pdf = LAB_ROOT / f"Lab{lab}" / f"Отчет_ЛР{lab}.pdf"
        if not pdf.exists() or pdf.stat().st_size < 30000:
            fail(f"не найден или слишком мал итоговый PDF: {pdf}")
        doc = fitz.open(pdf)
        if doc.page_count < 8:
            fail(f"слишком мало страниц в {pdf.name}: {doc.page_count}")
        all_text = "\n".join(page.get_text() for page in doc)
        normalized = re.sub(r"\s+", " ", all_text).lower()
        for heading in REQUIRED_HEADINGS:
            if heading.lower() not in normalized:
                fail(f"в {pdf.name} отсутствует раздел «{heading}»")
        for phrase in FORBIDDEN_TEXT:
            if phrase.lower() in normalized:
                fail(f"в {pdf.name} остался устаревший фрагмент: {phrase}")
        if lab == 1 and "gitverse" in normalized:
            fail("в отчёте ЛР1 не должно быть упоминаний GitVerse")
        if "бкс2601-04" in normalized:
            fail(f"в отчёте {pdf.name} осталась старая группа")
        for required in ["Матвеев Олег Игоревич", "БКС-2604", "Вариант", "Карташов Дмитрий Александрович"]: 
            if required.lower() not in normalized:
                fail(f"на титульном листе {pdf.name} отсутствует {required}")
        image_count = sum(len(page.get_images(full=True)) for page in doc)
        expected_screenshot_images = 2 * sum(
            1 for record in json.loads(MANIFEST.read_text(encoding="utf-8"))
            if record["lab"] == lab
        )
        if image_count < expected_screenshot_images + 1:
            fail(
                f"в {pdf.name} не встроены все пары скриншотов рабочего стола и окна: "
                f"{image_count} изображений"
            )
        if lab == 6:
            if "0.454649" not in normalized or "0.047040" not in normalized:
                fail("в ЛР6 не проверены граничные значения x=2 и x=3 средней ветви")
        if lab == 7:
            if "3061.335963" not in normalized or "118" not in normalized or not re.search(r"z\s*>\s*0\.1", normalized):
                fail("в ЛР7 отсутствует правильный результат z > 0.1: сумма 3061.335963, количество 118")
        if lab == 8:
            for expected_value in ["200", "501", "626"]:
                if expected_value not in normalized:
                    fail("в ЛР8 отсутствует контрольная проверка граничных значений n")
            if "наибольшее" not in normalized or "5" not in normalized:
                fail("в ЛР8 отсутствует описание искомой степени пятёрки")
        if lab == 9:
            if "rand_max" not in normalized or "седлов" not in normalized:
                fail("в ЛР9 отсутствует описание генератора или анализа седловых точек")
        preview_dir = REPORTS / "validation-previews"
        preview_dir.mkdir(parents=True, exist_ok=True)
        preview_pages = {0: "cover"}
        pages_text = [page.get_text().lower() for page in doc]
        pages_images = [len(page.get_images(full=True)) for page in doc]

        def find_following_image(start_index):
            for candidate in range(start_index + 1, len(doc)):
                if pages_images[candidate] > 0:
                    return candidate
            return None

        for page_index, page_text in enumerate(pages_text):
            if "схемы алгоритмов проекта" in page_text:
                candidate = find_following_image(page_index)
                if candidate is not None:
                    preview_pages[candidate] = "diagram_image"
            if "программный код проекта" in page_text:
                for candidate in range(page_index + 1, len(doc)):
                    if "#include" in pages_text[candidate] or "int main" in pages_text[candidate]:
                        preview_pages[candidate] = "first_code_listing"
                        break
            if "результаты выполнения проекта" in page_text:
                candidate = find_following_image(page_index)
                if candidate is not None:
                    preview_pages[candidate] = "first_actual_output"

        preview_pages[len(doc) - 1] = "conclusion"
        for page_index, label in preview_pages.items():
            page = doc[page_index]
            pixmap = page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False)
            pixmap.save(preview_dir / f"LR{lab}_{label}_page_{page_index + 1:02d}.png")
        doc.close()
        print(f"{pdf.relative_to(ROOT)}: PDF OK; page previews generated.")



def check_docx_reports():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for lab in LABS:
        path = LAB_ROOT / f"Lab{lab}" / f"Отчет_ЛР{lab}.docx"
        if not path.exists() or path.stat().st_size < 20000:
            fail(f"не найден или слишком мал итоговый DOCX: {path}")
        try:
            document = Document(path)
        except Exception as exc:
            fail(f"не удалось открыть {path.name}: {exc}")
        parts = [paragraph.text for paragraph in document.paragraphs]
        for table in document.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        normalized = re.sub(r"\s+", " ", " ".join(parts)).lower()
        for heading in REQUIRED_HEADINGS:
            if heading.lower() not in normalized:
                fail(f"в {path.name} отсутствует раздел «{heading}»")
        for required in ["Матвеев Олег Игоревич", "БКС-2604", "Карташов Дмитрий Александрович"]:
            if required.lower() not in normalized:
                fail(f"в {path.name} отсутствует {required}")
        if lab == 1 and "gitverse" in normalized:
            fail("в DOCX ЛР1 не должно быть упоминаний GitVerse")
        if "бкс2601-04" in normalized:
            fail(f"в DOCX {path.name} осталась старая группа")
        record_count = sum(1 for record in manifest if record["lab"] == lab)
        if len(document.inline_shapes) < record_count + 1:
            fail(
                f"в {path.name} мало изображений: найдено {len(document.inline_shapes)}, "
                f"ожидалось не менее {record_count + 1}"
            )
        try:
            with zipfile.ZipFile(path) as archive:
                if archive.testzip():
                    fail(f"повреждён архив DOCX: {path.name}")
        except Exception as exc:
            fail(f"не удалось проверить DOCX {path.name}: {exc}")
        print(f"{path.relative_to(ROOT)}: DOCX OK; images={len(document.inline_shapes)}")


def check_package():
    if not PACKAGE.exists() or PACKAGE.stat().st_size < 150000:
        fail("не создан архив итогового комплекта")
    with zipfile.ZipFile(PACKAGE) as archive:
        names = archive.namelist()
        for lab in LABS:
            matches = [name for name in names if name.endswith(f"Отчет_ЛР{lab}.pdf")]
            if not matches:
                fail(f"в ZIP не включён отчёт ЛР{lab}")
        if not any(name.endswith("ПЕРЕД_СДАЧЕЙ.txt") for name in names):
            fail("в ZIP отсутствует инструкция перед отправкой")
        for lab in LABS:
            if not any(name.endswith(f"Отчет_ЛР{lab}.docx") for name in names):
                fail(f"в ZIP не включён DOCX отчёт ЛР{lab}")
        broken = archive.testzip()
        if broken:
            fail(f"ошибка CRC в архиве: {broken}")
    print(f"ZIP-пакет проверен: {PACKAGE.stat().st_size} bytes.")
    if not DOCX_PACKAGE.exists() or DOCX_PACKAGE.stat().st_size < 100000:
        fail("не создан отдельный архив DOCX-отчётов")
    with zipfile.ZipFile(DOCX_PACKAGE) as archive:
        for lab in LABS:
            if not any(name.endswith(f"Отчет_ЛР{lab}.docx") for name in archive.namelist()):
                fail(f"в DOCX-архив не включён отчёт ЛР{lab}")
        broken = archive.testzip()
        if broken:
            fail(f"ошибка CRC в DOCX-архиве: {broken}")


def main():
    check_source_code()
    check_manifest_and_images()
    check_pdfs()
    check_docx_reports()
    check_package()
    old_reports = list(LAB_ROOT.glob("Lab*/Отчет_ЛР*_актуализированный.pdf"))
    if old_reports:
        fail("в репозитории остались дублирующие актуализированные отчёты")
    print("ВСЕ АВТОМАТИЧЕСКИЕ ПРОВЕРКИ ПРОЙДЕНЫ.")


if __name__ == "__main__":
    main()
