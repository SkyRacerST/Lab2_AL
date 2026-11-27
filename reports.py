"""Экспорт чека в .docx и .xlsx."""

from datetime import datetime
from pathlib import Path

from docx import Document
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

from restaurant import Order

OUT_DIR = Path("reports_output")


def _ensure_dir() -> Path:
    OUT_DIR.mkdir(exist_ok=True)
    return OUT_DIR


def export_docx(order: Order) -> Path:
    _ensure_dir()
    doc = Document()
    doc.add_heading("Чек ресторана", level=1)
    doc.add_paragraph(f"Дата: {datetime.now():%Y-%m-%d %H:%M}")
    doc.add_paragraph(f"Столик №{order.table_number} | Статус: {order.status}")

    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    hdr = table.rows[0].cells
    hdr[0].text = "Блюдо"
    hdr[1].text = "Тип"
    hdr[2].text = "Цена (руб.)"
    hdr[3].text = "Время (мин)"

    for d in order.dishes:
        cells = table.add_row().cells
        cells[0].text = d.name
        cells[1].text = d.__class__.__name__
        cells[2].text = f"{d.get_final_price():.2f}"
        cells[3].text = f"{d.prep_time:g}"

    doc.add_paragraph(f"\nПодытог: {order.calculate_subtotal():.2f} руб.")
    doc.add_paragraph(f"Скидка:  {order.calculate_discount():.2f} руб.")
    doc.add_paragraph(f"ИТОГО:   {order.calculate_total():.2f} руб.")
    doc.add_paragraph(f"Ожидание: ~{order.estimated_wait_time():g} мин")

    path = OUT_DIR / f"check_{datetime.now():%Y%m%d_%H%M%S}.docx"
    doc.save(path)
    return path


def export_xlsx(order: Order) -> Path:
    _ensure_dir()
    wb = Workbook()
    ws = wb.active
    ws.title = "Чек"

    ws["A1"] = "Чек ресторана"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"Дата: {datetime.now():%Y-%m-%d %H:%M}"
    ws["A3"] = f"Столик №{order.table_number}"

    headers = ["Блюдо", "Тип", "Цена (руб.)", "Время (мин)"]
    ws.append([])
    ws.append(headers)
    for cell in ws[5]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")

    for d in order.dishes:
        ws.append([d.name, d.__class__.__name__,
                   d.get_final_price(), d.prep_time])

    ws.append([])
    ws.append(["Подытог", "", order.calculate_subtotal()])
    ws.append(["Скидка", "", order.calculate_discount()])
    ws.append(["ИТОГО", "", order.calculate_total()])
    ws.append(["Ожидание (мин)", "", order.estimated_wait_time()])

    for col in ("A", "B", "C", "D"):
        ws.column_dimensions[col].width = 22

    path = OUT_DIR / f"check_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    wb.save(path)
    return path