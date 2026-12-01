import csv
import io
import re
from dataclasses import dataclass, field
from datetime import date
from xml.sax.saxutils import escape

from django.http import HttpResponse

PRESENT = 'PRESENT'
ABSENT = 'ABSENT'

PAGE_WIDTH_CM = 21.0
PAGE_HEIGHT_CM = 29.7
MARGIN_CM = 1.5

SUMMARY_WIDTHS_CM = [1.0, 2.6, 7.0, 1.7, 1.9, 1.8, 2.0]  # 18.0 cm
ONE_DATE_WIDTHS_CM = [1.2, 3.2, 10.4, 3.2]              # 18.0 cm


@dataclass
class ReportRow:
    number: int
    student_id: int
    name: str
    held: int
    attended: int
    absent: int
    percent: float = None
    day_status: str = ''


@dataclass
class Report:
    course_code: str
    course_title: str
    semester_label: str
    teacher: str
    filter_date: date = None
    dates: list = field(default_factory=list)
    class_on_date: bool = True
    rows: list = field(default_factory=list)

    @property
    def title(self) -> str:
        return f'{self.course_code} - {self.course_title}'

    @property
    def meta_line(self) -> str:
        scope = f'Date: {day_text(self.filter_date)}' if self.filter_date else f'Classes: {len(self.dates)}'
        return f'{self.semester_label}  |  {self.teacher}  |  {scope}'


def day_text(day) -> str:
    return f'{day:%d %b %Y}'


def percent_text(value) -> str:
    return '-' if value is None else f'{value}%'


XML_ILLEGAL = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]')


def clean_text(value) -> str:
    return XML_ILLEGAL.sub('', str(value))


def spreadsheet_text(value) -> str:
    value = str(value)
    return f"'{value}" if value[:1] in ('=', '+', '-', '@', '\t', '\r') else value


def build_report(course_info, filter_date=None) -> Report:
    from apps.academic.serializers import person_name
    from apps.academic.stats import course_numbers
    from apps.attendance.models import AttendanceLog

    numbers = course_numbers([course_info])[course_info.id]
    class_dates = sorted(numbers.class_dates)
    present = set(
        AttendanceLog.objects.filter(course_info=course_info, status=AttendanceLog.Status.PRESENT)
        .values_list('student_id', 'date').distinct()
    )

    report = Report(
        course_code=clean_text(course_info.course.code),
        course_title=clean_text(course_info.course.title),
        semester_label=clean_text(course_info.semester.label),
        teacher=clean_text(person_name(course_info.teacher.user)) if course_info.teacher_id else '-',
        filter_date=filter_date,
        dates=[filter_date] if filter_date else class_dates,
        class_on_date=filter_date in class_dates if filter_date else True,
    )

    for number, (profile_id, n) in enumerate(numbers.students.items(), 1):
        membership = n.membership
        status = ''
        if filter_date and report.class_on_date and filter_date in n.dates:
            status = PRESENT if (profile_id, filter_date) in present else ABSENT
        user = membership.student.user
        report.rows.append(ReportRow(
            number=number,
            student_id=membership.student.student_id,
            name=clean_text(person_name(user)),
            held=n.held,
            attended=n.attended,
            absent=max(0, n.held - n.attended),
            percent=n.percent,
            day_status=status,
        ))
    return report


def export_csv(course_info, filter_date=None):
    report = build_report(course_info, filter_date)
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="{_filename(course_info, filter_date, "csv")}"'
    response.write('\ufeff')

    writer = csv.writer(response)
    if filter_date:
        writer.writerow(['Student ID', 'Name', 'Status'])
        for row in report.rows:
            writer.writerow([row.student_id, spreadsheet_text(row.name), row.day_status.capitalize()])
    else:
        writer.writerow(['Student ID', 'Name', 'Held', 'Present', 'Absent', '%'])
        for row in report.rows:
            pct = '' if row.percent is None else f'{row.percent}%'
            writer.writerow([row.student_id, spreadsheet_text(row.name), row.held, row.attended, row.absent, pct])
    return response


def export_xlsx(course_info, filter_date=None):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, Side
    from openpyxl.utils import get_column_letter

    report = build_report(course_info, filter_date)
    wb = Workbook()
    ws = wb.active
    ws.title = 'Attendance'

    bold = Font(bold=True, size=10)
    center = Alignment(horizontal='center', vertical='center')
    left = Alignment(horizontal='left', vertical='center')
    thin = Side(style='thin', color='000000')
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    ws.cell(row=1, column=1, value=spreadsheet_text(report.title)).font = Font(bold=True, size=12)
    ws.cell(row=2, column=1, value=spreadsheet_text(report.meta_line)).font = Font(size=10)
    header_row = 4

    headers = ['#', 'Student ID', 'Name', 'Status'] if filter_date else ['#', 'Student ID', 'Name', 'Held', 'Present', 'Absent', '%']
    for col, text in enumerate(headers, 1):
        cell = ws.cell(row=header_row, column=col, value=text)
        cell.font, cell.border, cell.alignment = bold, border, center

    for index, row in enumerate(report.rows):
        r = header_row + 1 + index
        if filter_date:
            values = [row.number, row.student_id, spreadsheet_text(row.name), row.day_status.capitalize()]
            for col, value in enumerate(values, 1):
                cell = ws.cell(row=r, column=col, value=value)
                cell.border, cell.alignment = border, (left if col == 3 else center)
        else:
            values = [row.number, row.student_id, spreadsheet_text(row.name), row.held, row.attended, row.absent]
            for col, value in enumerate(values, 1):
                cell = ws.cell(row=r, column=col, value=value)
                cell.border, cell.alignment = border, (left if col == 3 else center)
            pct_cell = ws.cell(row=r, column=7, value=None if row.percent is None else round(row.percent / 100, 3))
            pct_cell.number_format = '0.0%'
            pct_cell.border, pct_cell.alignment = border, center

    for col in range(1, len(headers) + 1):
        letter = get_column_letter(col)
        values = [ws.cell(row=r, column=col).value for r in range(header_row, header_row + 1 + len(report.rows))]
        ws.column_dimensions[letter].width = min(max((len(str(v or '')) for v in values), default=8) + 4, 36)

    buffer = io.BytesIO()
    wb.save(buffer)
    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = f'attachment; filename="{_filename(course_info, filter_date, "xlsx")}"'
    return response


def export_pdf(course_info, filter_date=None):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    report = build_report(course_info, filter_date)
    page_width, page_height = A4
    margin = MARGIN_CM * cm

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=(page_width, page_height),
        leftMargin=margin, rightMargin=margin, topMargin=margin, bottomMargin=margin,
        title=f'{report.course_code} attendance',
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('ReportTitle', parent=styles['Normal'], fontName='Helvetica-Bold',
                                 fontSize=12, leading=15, spaceAfter=2, textColor=colors.black)
    meta_style = ParagraphStyle('ReportMeta', parent=styles['Normal'], fontName='Helvetica',
                                fontSize=9, leading=12, textColor=colors.black)
    name_style = ParagraphStyle('Name', parent=styles['Normal'], fontName='Helvetica',
                                fontSize=8.5, leading=10, textColor=colors.black)

    table_style = TableStyle([
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 8.5),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (2, 1), (2, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ])

    def name_cell(row):
        return Paragraph(escape(row.name), name_style)

    if filter_date:
        data = [['#', 'Student ID', 'Name', 'Status']]
        for row in report.rows:
            data.append([row.number, row.student_id, name_cell(row), row.day_status.capitalize()])
        widths = ONE_DATE_WIDTHS_CM
    else:
        data = [['#', 'Student ID', 'Name', 'Held', 'Present', 'Absent', '%']]
        for row in report.rows:
            data.append([
                row.number, row.student_id, name_cell(row),
                row.held, row.attended, row.absent, percent_text(row.percent),
            ])
        widths = SUMMARY_WIDTHS_CM

    table = Table(data, colWidths=[w * cm for w in widths], repeatRows=1)
    table.setStyle(table_style)

    story = [
        Paragraph(escape(report.title), title_style),
        Paragraph(escape(report.meta_line), meta_style),
        Spacer(1, 0.35 * cm),
        table,
    ]

    def page_number(canvas, _doc):
        canvas.saveState()
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.black)
        canvas.drawRightString(page_width - margin, 0.8 * cm, f'Page {canvas.getPageNumber()}')
        canvas.restoreState()

    doc.build(story, onFirstPage=page_number, onLaterPages=page_number)

    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{_filename(course_info, filter_date, "pdf")}"'
    return response


def export_docx(course_info, filter_date=None):
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.shared import Cm, Pt

    report = build_report(course_info, filter_date)
    doc = Document()
    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(9.5)

    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Cm(PAGE_WIDTH_CM), Cm(PAGE_HEIGHT_CM)
    section.left_margin = section.right_margin = Cm(MARGIN_CM)
    section.top_margin = section.bottom_margin = Cm(MARGIN_CM)

    title = doc.add_paragraph()
    title_run = title.add_run(report.title)
    title_run.bold = True
    title_run.font.size = Pt(12)
    title.paragraph_format.space_after = Pt(2)

    meta = doc.add_paragraph(report.meta_line)
    meta.paragraph_format.space_after = Pt(8)

    if filter_date:
        widths = ONE_DATE_WIDTHS_CM
        table = _docx_table(doc, ['#', 'Student ID', 'Name', 'Status'], widths)
        for row in report.rows:
            _docx_row(table, [row.number, row.student_id, row.name, row.day_status.capitalize()], widths, left_columns=(2,))
    else:
        widths = SUMMARY_WIDTHS_CM
        table = _docx_table(doc, ['#', 'Student ID', 'Name', 'Held', 'Present', 'Absent', '%'], widths)
        for row in report.rows:
            values = [
                row.number, row.student_id, row.name,
                row.held, row.attended, row.absent, percent_text(row.percent),
            ]
            _docx_row(table, values, widths, left_columns=(2,))

    buffer = io.BytesIO()
    doc.save(buffer)
    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    )
    response['Content-Disposition'] = f'attachment; filename="{_filename(course_info, filter_date, "docx")}"'
    return response


def _docx_table(doc, headers, widths_cm):
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt

    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    header = table.rows[0]
    repeat = OxmlElement('w:tblHeader')
    repeat.set(qn('w:val'), 'true')
    header._tr.get_or_add_trPr().append(repeat)
    for cell, text, width in zip(header.cells, headers, widths_cm):
        cell.width = Cm(width)
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run(str(text))
        run.bold = True
        run.font.size = Pt(8.5)
    return table


def _docx_row(table, values, widths_cm, left_columns=()):
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Cm, Pt

    cells = table.add_row().cells
    for i, (cell, value, width) in enumerate(zip(cells, values, widths_cm)):
        cell.width = Cm(width)
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT if i in left_columns else WD_ALIGN_PARAGRAPH.CENTER
        para.add_run(str(value)).font.size = Pt(8.5)
    return cells


def _filename(course_info, filter_date, ext):
    code = re.sub(r'[^A-Za-z0-9_-]+', '_', course_info.course.code).strip('_') or 'course'
    if filter_date:
        return f'{code}_attendance_{filter_date}.{ext}'
    return f'{code}_attendance.{ext}'
