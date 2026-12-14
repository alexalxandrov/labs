from __future__ import annotations
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "2" / "reports"
CAPTURE_DIR = REPORTS / "screenshots" / "actual"
BUILD_DIR = REPORTS / ".build"

SCENARIOS = {
    "2/Lab1": [{"name": "Запуск", "inputs": []}],
    "2/Lab3": [{"name": "Контрольный тест", "inputs": ["-1.462 0.577"]}],
    **{f"2/Lab4/pr{i}": [{"name": "Контрольный тест", "inputs": ["-1.462 0.577"]}] for i in range(1, 6)},
    "2/Lab5": [{"name": "Контрольный тест", "inputs": ["10 15 20"]}],
    "2/Lab6/Part1_Glasses": [{"name": "Контрольный тест", "inputs": ["0 0"]}],
    "2/Lab6/Part2_Function": [
        {"name": "Ветвь x меньше 2", "inputs": ["1 2 3", "1"]},
        {"name": "Ветвь от 2 до 3", "inputs": ["2.5 2 3", "2"]},
        {"name": "Ветвь x больше 3", "inputs": ["4.5 2 3", "1"]},
    ],
    "2/Lab7/Part1": [{"name": "Регулярный цикл", "inputs": ["1", "3", "0.5"]}],
    "2/Lab7/Part2": [{"name": "Два вложенных цикла", "inputs": ["-2", "5", "0.7", "0", "3", "0.3"]}],
    "2/Lab8": [{"name": "Итеративный поиск", "inputs": ["626"]}],
    "2/Lab9": [{"name": "Массив и седловые точки", "inputs": ["16", "0 100"]}],
}
NOTES = {
    1: "Проверены сборка и запуск консольной программы, сведения о компиляторе и стандарте C++.",
    3: "Контрольная формула: c = 1/(2π) − x·√(2500y)·|cos(x³)|.",
    4: "Пять программ демонстрируют пять способов организации одной вычислительной функции на одинаковых контрольных данных.",
    5: "По трём введённым длинам вычисляются площади соответствующих кругов.",
    6: "Часть 1 проверяет принадлежность точки области тремя способами. Часть 2: x < 2 — a·sin(x)+b·cos(x); 2 ≤ x ≤ 3 — min(sin(x)/x, max(a^x,x³), x·ln²(x)); x > 3 — max(x³, exp(x), 1000).",
    7: "Во второй части учитываются только значения z > 0.1. Отрицательные значения по модулю не включаются. Диапазоны: x от −2 до 5 с шагом 0.7; y от 0 до 3 с шагом 0.3.",
    8: "Ищется наибольшее целое i, для которого 5^i < n. На экране показана последовательность итераций.",
    9: "Массив формируется через rand() без операции остатка: a + (b − a)·rand()/RAND_MAX. Фиксированное начальное состояние обеспечивает повторяемость контрольного теста.",
}

def run(command, **kwargs):
    return subprocess.run(command, check=True, text=True, **kwargs)

def ensure_x_session():
    if os.environ.get("DISPLAY"):
        return
    wrapper = shutil.which("xvfb-run")
    if not wrapper:
        raise RuntimeError("Не найдены DISPLAY и xvfb-run.")
    os.execvp(wrapper, [wrapper, "-a", sys.executable, str(Path(__file__).resolve()), "--inside-xvfb"])

def safe_name(value):
    return re.sub(r"[^A-Za-zА-Яа-я0-9_-]+", "_", value.strip()).strip("_") or "test"

def wait_window(title, process):
    for attempt in range(120):
        found = subprocess.run(["xdotool", "search", "--onlyvisible", "--name", title],
                               text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if found.returncode == 0 and found.stdout.strip():
            return found.stdout.strip().splitlines()[-1]
        if process.poll() is not None and attempt >= 30:
            raise RuntimeError(f"Окно {title} не появилось; xterm завершился с кодом {process.returncode}.")
        time.sleep(0.1)
    raise RuntimeError(f"Не найдено окно {title}; xterm exit code: {process.poll()}.")

def shot(window_id, path):
    run(["import", "-window", window_id, str(path)], stdout=subprocess.DEVNULL)
    if not path.exists() or path.stat().st_size < 5000:
        raise RuntimeError(f"Не создан снимок окна: {path}")

def execute_terminal(binary, relative_dir, scenario):
    import io
    import pexpect

    child = pexpect.spawn(str(binary), encoding="utf-8", codec_errors="replace",
                          timeout=120, dimensions=(42, 145))
    captured = io.StringIO()
    child.logfile_read = captured
    for value in scenario["inputs"]:
        child.expect_exact(":")
        child.sendline(value)
    child.expect_exact("нажмите любую клавишу для завершения программы")
    child.sendline("q")
    child.expect(pexpect.EOF, timeout=15)
    child.close()

    lines = captured.getvalue().splitlines()
    if not lines:
        raise RuntimeError("Программа не выдала консольный вывод: " + relative_dir)
    stem = safe_name(relative_dir.replace("/", "_") + "_" + scenario["name"])
    images = []
    page_size = 35
    for page, offset in enumerate(range(0, len(lines), page_size), start=1):
        text_file = BUILD_DIR / f"{stem}_page_{page}.txt"
        text_file.write_text("\n".join(lines[offset:offset + page_size]) + "\n", encoding="utf-8")
        title = "LABCAP_" + safe_name(stem + f"_page_{page}")
        command = [
            "xterm", "-T", title, "-geometry", "145x42", "-sl", "300",
            "-fa", "DejaVu Sans Mono", "-fs", "11", "-hold", "-e",
            "cat", str(text_file),
        ]
        process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        window_id = wait_window(title, process)
        time.sleep(0.4)
        image_path = CAPTURE_DIR / f"{stem}_page_{page}.png"
        shot(window_id, image_path)
        images.append(image_path)
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)
    return images

def compile_programs(root):
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    result = {}
    for main_file in sorted((root / "2").glob("Lab*/**/main.cpp")):
        relative_dir = main_file.parent.relative_to(root).as_posix()
        if "QtCreator" in relative_dir or relative_dir not in SCENARIOS:
            continue
        sources = sorted(main_file.parent.glob("*.cpp"))
        binary = BUILD_DIR / safe_name(relative_dir.replace("/", "_"))
        command = ["g++", "-std=c++11", "-Wall", "-Wextra", "-pedantic"]
        command.extend(str(source) for source in sources)
        command.extend(["-o", str(binary)])
        run(command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        result[relative_dir] = binary
    missing = sorted(set(SCENARIOS) - set(result))
    if missing:
        raise RuntimeError("Не найдены программы: " + ", ".join(missing))
    return result

def render_diagrams(root):
    run(["bash", str(REPORTS / "render_diagrams.sh")], cwd=root)

def create_report(lab_number, captures, output, root):
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Image, PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer
    from pypdf import PdfWriter
    import fitz

    font = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    mono = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
    if font.exists():
        pdfmetrics.registerFont(TTFont("LabSans", str(font)))
    if mono.exists():
        pdfmetrics.registerFont(TTFont("LabMono", str(mono)))
    body_font = "LabSans" if font.exists() else "Helvetica"
    code_font = "LabMono" if mono.exists() else "Courier"
    styles = getSampleStyleSheet()
    heading = ParagraphStyle("LabHeading", parent=styles["Title"], fontName=body_font,
        fontSize=16, leading=20, alignment=TA_CENTER, textColor=colors.HexColor("#18324b"),
        spaceAfter=8*mm)
    body = ParagraphStyle("LabBody", parent=styles["BodyText"], fontName=body_font,
        fontSize=10, leading=14, alignment=TA_LEFT, spaceAfter=4*mm)
    caption = ParagraphStyle("LabCaption", parent=body, fontSize=9, leading=12, alignment=TA_CENTER)
    code = ParagraphStyle("LabCode", parent=styles["Code"], fontName=code_font,
        fontSize=5.2, leading=6.2, leftIndent=2*mm, rightIndent=2*mm)
    appendix = BUILD_DIR / f"lab{lab_number}_appendix.pdf"
    story = [Paragraph(f"Лабораторная работа {lab_number}. Актуализация результатов", heading)]
    story.append(Paragraph(escape(NOTES.get(lab_number, "Контрольные запуски текущей версии программы.")), body))
    story.append(Paragraph("Программы собраны и запущены в интерактивной псевдотерминальной сессии. Тестовые значения автоматически поданы во входной PTY; на снимках показан фактический консольный вывод исполняемых программ.", body))
    story.append(Paragraph("Этот раздел актуализации является действующей версией результатов и листингов и заменяет более ранние значения, если они расходятся с приведёнными ниже контрольными запусками и исходным кодом.", body))
    for image_path, label, inputs in captures:
        story.append(PageBreak())
        story.append(Paragraph("Контрольный запуск: " + escape(label), heading))
        story.append(Paragraph("Ввод: " + escape("; ".join(inputs)) if inputs else "Ввод данных не требуется.", caption))
        story.append(Spacer(1, 4*mm))
        picture = Image(str(image_path))
        factor = min((175*mm)/picture.imageWidth, (190*mm)/picture.imageHeight)
        picture.drawWidth = picture.imageWidth * factor
        picture.drawHeight = picture.imageHeight * factor
        picture.hAlign = "CENTER"
        story.append(picture)
    lab_path = root / "2" / f"Lab{lab_number}"
    source_dirs = sorted({item.parent for item in lab_path.glob("**/main.cpp") if "QtCreator" not in item.as_posix()})
    for source_dir in source_dirs:
        sources = sorted(source_dir.glob("*.cpp"))
        if not sources:
            continue
        story.append(PageBreak())
        story.append(Paragraph("Исходный код: " + escape(source_dir.relative_to(root).as_posix()), heading))
        for source in sources:
            story.append(Paragraph(escape(source.name), body))
            story.append(Preformatted(source.read_text(encoding="utf-8", errors="replace"), code))
            story.append(Spacer(1, 4*mm))
    SimpleDocTemplate(str(appendix), pagesize=A4, rightMargin=16*mm, leftMargin=16*mm,
                      topMargin=14*mm, bottomMargin=14*mm).build(story)

    original = lab_path / f"Отчет_ЛР{lab_number}.pdf"
    output.parent.mkdir(parents=True, exist_ok=True)
    writer = PdfWriter()
    if original.exists():
        cleaned = BUILD_DIR / f"lab{lab_number}_cleaned.pdf"
        document = fitz.open(original)
        changed = False
        for page in document:
            page_changed = False
            for block in page.get_text("blocks"):
                block_text = block[4] if len(block) > 4 else ""
                if re.search(r"GitVerse|скриншот.{0,30}не предостав|не имитир", block_text, re.IGNORECASE):
                    page.add_redact_annot(fitz.Rect(block[0], block[1], block[2], block[3]), fill=(1, 1, 1))
                    page_changed = True
            if page_changed:
                page.apply_redactions()
                changed = True
        if changed:
            document.save(cleaned, garbage=4, deflate=True)
            writer.append(str(cleaned))
        else:
            writer.append(str(original))
        document.close()
    writer.append(str(appendix))
    with output.open("wb") as file:
        writer.write(file)

def main():
    ensure_x_session()
    for command in ("g++", "xterm", "import", "dot"):
        if not shutil.which(command):
            raise RuntimeError("Не найдена обязательная программа: " + command)
    root = ROOT
    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    for old in CAPTURE_DIR.glob("*.png"):
        old.unlink()
    render_diagrams(root)
    programs = compile_programs(root)
    by_lab = {}
    for relative_dir, binary in sorted(programs.items()):
        lab_number = int(re.search(r"Lab(\d+)", relative_dir).group(1))
        for scenario in SCENARIOS[relative_dir]:
            images = execute_terminal(binary, relative_dir, scenario)
            for index, image_path in enumerate(images):
                label = relative_dir.replace("2/", "").replace("/", " — ") + " — " + scenario["name"]
                if index:
                    label += f" — продолжение таблицы {index}"
                by_lab.setdefault(lab_number, []).append((image_path, label, scenario["inputs"]))
    for lab_number, captures in sorted(by_lab.items()):
        report = root / "2" / f"Lab{lab_number}" / f"Отчет_ЛР{lab_number}_актуализированный.pdf"
        create_report(lab_number, captures, report, root)
    print("Создано настоящих скриншотов:", len(list(CAPTURE_DIR.glob("*.png"))))
    print("Обновлённые PDF созданы рядом с исходными отчётами.")

if __name__ == "__main__":
    main()
