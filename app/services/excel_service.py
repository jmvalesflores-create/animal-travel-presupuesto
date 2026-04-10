from datetime import datetime
from io import BytesIO
from pathlib import Path

from openpyxl import Workbook, load_workbook

from app.config.field_mapping import FIELD_MAPPING
from app.schemas.presupuesto import PresupuestoRequest


TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "templates" / "presupuesto_base.xlsx"
SHEET_NAME = "Presupuesto"


def _ensure_template_exists() -> None:
    if TEMPLATE_PATH.exists():
        return

    TEMPLATE_PATH.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    ws = wb.active
    ws.title = SHEET_NAME

    ws["A2"] = "Presupuesto"
    ws["A4"] = "Cliente"
    ws["A5"] = "Contacto"
    ws["E4"] = "Fecha"
    ws["A9"] = "Descripcion"
    ws["A19"] = "Resumen"
    ws["F20"] = "Subtotal"
    ws["F21"] = "IVA"
    ws["F22"] = "Total"
    ws["G22"] = "=G20+G21"

    wb.save(TEMPLATE_PATH)
    wb.close()


def generate_presupuesto_excel(payload: PresupuestoRequest) -> tuple[bytes, str]:
    _ensure_template_exists()

    wb = load_workbook(TEMPLATE_PATH)
    ws = wb[SHEET_NAME] if SHEET_NAME in wb.sheetnames else wb.active

    data = payload.model_dump()
    data["fecha"] = payload.fecha.strftime("%Y-%m-%d")

    for field_name, cell_ref in FIELD_MAPPING.items():
        ws[cell_ref] = data.get(field_name)

    output = BytesIO()
    wb.save(output)
    wb.close()

    output.seek(0)

    filename = f"presupuesto_{datetime.utcnow().strftime('%Y%m%d_%H%M%S_%f')}.xlsx"
    return output.getvalue(), filename
