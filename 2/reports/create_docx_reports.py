from __future__ import annotations

import json
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Cm, Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

from create_final_reports import (
    CONTENT,
    DIAGRAMS,
    LAB_ROOT,
    MANIFEST,
    PACKAGE,
    ROOT,
    SOURCE_FILES,
    create_submission_zip,
)

LABS = [1, 3, 4, 5, 6, 7, 8, 9]
DOCX_PACKAGE = LAB_ROOT / "Отчеты_DOCX_вариант15.zip"
STUDENT = "Матвеев Олег Игоревич"
GROUP = "БКС-2604"
TEACHER = "Карташов Дмитрий Александрович"


def set_font(run, name="Times New Roman", size=14, bold=None):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


def set_cell_text(cell, value, header=False):
    cell.text = ""
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if header else WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.space_before = Pt(2)
    paragraph.paragraph_format.line_spacing = 1.0
    run = paragraph.add_run(str(value))
    set_font(run, size=9, bold=True if header else False)


def add_page_field(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    field_run = OxmlElement("w:r")
    field_text = OxmlElement("w:t")
    field_text.text = "1"
    field_run.append(field_text)
    field.append(field_run)
    run._r.addnext(field)


def set_table_header_repeat(row):
    properties = row._tr.get_or_add_trPr()
    repeat = OxmlElement("w:tblHeader")
    repeat.set(qn("w:val"), "true")
    properties.append(repeat)


def add_heading(doc, text, level=1):
    paragraph = doc.add_paragraph()
    paragraph.style = doc.styles[f"Heading {level}"]
    paragraph.paragraph_format.keep_with_next = True
    paragraph.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    paragraph.paragraph_format.space_after = Pt(5)
    run = paragraph.add_run(text)
    set_font(run, size=14 if level == 1 else 12, bold=True)
    return paragraph


def add_body(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.first_line_indent = Cm(1.25)
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run(text)
    set_font(run, size=14)
    return paragraph


def add_caption(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(3)
    paragraph.paragraph_format.space_after = Pt(7)
    run = paragraph.add_run(text)
    set_font(run, size=10)
    return paragraph


def add_picture_fit(doc, path, max_width_cm=16.0, max_height_cm=21.0):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Не найден рисунок: {path}")
    with Image.open(path) as picture:
        width, height = picture.size
    scale = min(max_width_cm / width, max_height_cm / height)
    shape = doc.add_picture(
        str(path),
        width=Cm(width * scale),
        height=Cm(height * scale),
    )
    shape._inline.docPr.set("descr", path.name)
    return shape


def add_test_table(doc, rows):
    if not rows:
        return
    table = doc.add_table(rows=1, cols=len(rows[0]))
    table.style = "Table Grid"
    table.autofit = True
    set_table_header_repeat(table.rows[0])
    for index, value in enumerate(rows[0]):
        set_cell_text(table.rows[0].cells[index], value, header=True)
    for row_data in rows[1:]:
        cells = table.add_row().cells
        for index, value in enumerate(row_data):
            set_cell_text(cells[index], value)
    doc.add_paragraph()


def create_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(14)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(3)

    for style_name, font_size in (("Heading 1", 14), ("Heading 2", 12)):
        style = doc.styles[style_name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.size = Pt(font_size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)

    if "CodeListing" not in doc.styles:
        code_style = doc.styles.add_style("CodeListing", WD_STYLE_TYPE.PARAGRAPH)
    else:
        code_style = doc.styles["CodeListing"]
    code_style.font.name = "Courier New"
    code_style._element.rPr.rFonts.set(qn("w:eastAsia"), "Courier New")
    code_style.font.size = Pt(9)
    code_style.paragraph_format.line_spacing = 1.0
    code_style.paragraph_format.space_after = Pt(0)
    code_style.paragraph_format.left_indent = Cm(0.2)
    code_style.paragraph_format.right_indent = Cm(0.1)


def add_cover(doc, lab_number, content):
    lines = [
        "МИНИСТЕРСТВО ЦИФРОВОГО РАЗВИТИЯ, СВЯЗИ И МАССОВЫХ КОММУНИКАЦИЙ РФ",
        "МОСКОВСКИЙ ТЕХНИЧЕСКИЙ УНИВЕРСИТЕТ СВЯЗИ И ИНФОРМАТИКИ",
    ]
    for line in lines:
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(6)
        set_font(paragraph.add_run(line), size=10, bold=True)

    for _ in range(3):
        doc.add_paragraph()

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(12)
    set_font(
        paragraph.add_run(f"ОТЧЁТ ПО ЛАБОРАТОРНОЙ РАБОТЕ № {lab_number}"),
        size=16,
        bold=True,
    )

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(30)
    set_font(paragraph.add_run(content["title"]), size=12)

    table = doc.add_table(rows=0, cols=2)
    table.autofit = False
    table.columns[0].width = Cm(4.2)
    table.columns[1].width = Cm(10.0)
    for left, right in [
        ("Дисциплина:", "Введение в информационные технологии"),
        ("Студент:", STUDENT),
        ("Группа:", GROUP),
        ("Вариант:", "15"),
        ("Преподаватель:", TEACHER),
    ]:
        cells = table.add_row().cells
        cells[0].width = Cm(4.2)
        cells[1].width = Cm(10.0)
        set_cell_text(cells[0], left)
        set_cell_text(cells[1], right)

    for _ in range(4):
        doc.add_paragraph()

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(paragraph.add_run("МОСКВА — 2026"), size=11, bold=True)
    doc.add_page_break()


def add_diagrams(doc, lab_number):
    doc.add_page_break()
    add_heading(doc, "4. Схемы алгоритмов проекта", 1)
    for index, (relative_path, caption) in enumerate(DIAGRAMS[lab_number], start=1):
        if index > 1:
            doc.add_page_break()
        add_picture_fit(doc, ROOT / relative_path, max_width_cm=16.0, max_height_cm=21.0)
        add_caption(doc, caption)


def add_code_appendix(doc, lab_number):
    doc.add_page_break()
    add_heading(doc, "5. Программный код проекта", 1)
    add_body(doc, "Ниже приведены исходные файлы проекта.")
    for index, relative in enumerate(SOURCE_FILES[lab_number], start=1):
        path = ROOT / relative
        if not path.exists():
            raise FileNotFoundError(f"Не найден исходный файл: {relative}")
        source = path.read_text(encoding="utf-8")
        if index > 1:
            doc.add_page_break()
        add_heading(doc, "Листинг — " + relative, 2)
        paragraph = doc.add_paragraph(style="CodeListing")
        paragraph.paragraph_format.keep_together = False
        paragraph.add_run(source.rstrip())


def add_results(doc, lab_number, manifest):
    records = [item for item in manifest if item["lab"] == lab_number]
    if not records:
        raise RuntimeError(f"Нет снимков для лабораторной работы {lab_number}")
    doc.add_page_break()
    add_heading(doc, "6. Результаты выполнения проекта", 1)
    add_body(
        doc,
        "На рисунках приведены результаты запуска программ с указанными входными данными.",
    )
    for index, record in enumerate(records, start=1):
        if index > 1:
            doc.add_page_break()
        add_heading(doc, record["label"], 2)
        if record.get("inputs"):
            values = " ; ".join(record["inputs"])
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.space_after = Pt(4)
            set_font(paragraph.add_run("Введённые значения: " + values), size=9)
        desktop_image = record.get("desktop_image")
        if not desktop_image:
            raise RuntimeError(f"Для снимка {record['label']} нет снимка рабочего стола.")
        add_picture_fit(doc, ROOT / desktop_image, max_width_cm=16.0, max_height_cm=9.0)
        add_caption(doc, "Рабочий стол с открытым окном программы.")
        window_image = record.get("image")
        if not window_image:
            raise RuntimeError(f"Для снимка {record['label']} нет изображения окна.")
        add_picture_fit(doc, ROOT / window_image, max_width_cm=16.0, max_height_cm=9.0)
        add_caption(doc, "Окно программы с результатом выполнения.")


def make_report(lab_number, content, manifest):
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(1.7)
    section.bottom_margin = Cm(1.7)
    section.header_distance = Cm(0.8)
    section.footer_distance = Cm(0.8)
    section.different_first_page_header_footer = True
    create_styles(doc)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(header.add_run(f"Лабораторная работа № {lab_number} · Вариант 15"), size=9)

    add_page_field(section.footer.paragraphs[0])

    properties = doc.core_properties
    properties.title = f"Отчёт по лабораторной работе № {lab_number} — вариант 15"
    properties.subject = content["title"]
    properties.author = ""
    properties.last_modified_by = ""
    properties.keywords = ""
    properties.comments = ""
    properties.category = ""

    add_cover(doc, lab_number, content)

    add_heading(doc, "1. Цель работы", 1)
    add_body(doc, content["objective"])

    add_heading(doc, "2. Общее и индивидуальное задание", 1)
    add_body(doc, content["general"])
    add_body(doc, content["task"])

    add_heading(doc, "3. Формализация и уточнение задания", 1)
    add_body(doc, content["formal"])

    add_diagrams(doc, lab_number)
    add_code_appendix(doc, lab_number)

    doc.add_page_break()
    add_heading(doc, "6.1. Контрольные тесты", 2)
    add_test_table(doc, content["tests"])

    add_results(doc, lab_number, manifest)

    doc.add_page_break()
    add_heading(doc, "7. Доказательство правильности результатов", 1)
    add_body(doc, content["proof"])

    add_heading(doc, "8. Заключение", 1)
    add_body(doc, content["conclusion"])

    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(8)
    set_font(
        paragraph.add_run(
            "Методические указания: лабораторная работа № "
            + str(lab_number)
            + ", вариант 15."
        ),
        size=9,
    )

    output = LAB_ROOT / f"Lab{lab_number}" / f"Отчет_ЛР{lab_number}.docx"
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return output


def create_docx_reports():
    if not MANIFEST.exists():
        raise FileNotFoundError(f"Сначала выполните скрипт снимков: {MANIFEST}")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    outputs = []
    for lab_number in LABS:
        outputs.append(make_report(lab_number, CONTENT[lab_number], manifest))

    create_submission_zip()
    with zipfile.ZipFile(PACKAGE, "a", compression=zipfile.ZIP_DEFLATED) as archive:
        for lab_number, output in zip(LABS, outputs):
            archive.write(output, arcname=f"Отчёты/Отчет_ЛР{lab_number}.docx")

    if DOCX_PACKAGE.exists():
        DOCX_PACKAGE.unlink()
    with zipfile.ZipFile(DOCX_PACKAGE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for lab_number, output in zip(LABS, outputs):
            archive.write(output, arcname=f"Отчет_ЛР{lab_number}.docx")

    print("Созданы восемь редактируемых DOCX-копий отчётов.")
    for output in outputs:
        print(f"{output.relative_to(ROOT)}: {output.stat().st_size} bytes")
    print(f"Архив обновлён: {PACKAGE.relative_to(ROOT)}")
    return outputs


if __name__ == "__main__":
    create_docx_reports()
