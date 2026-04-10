from fastapi import APIRouter, HTTPException, Response

from app.schemas.presupuesto import PresupuestoRequest
from app.services.excel_service import generate_presupuesto_excel

router = APIRouter(prefix="/api/v1/presupuestos", tags=["presupuestos"])


@router.post("/generar")
def generar_presupuesto(payload: PresupuestoRequest) -> Response:
    try:
        file_bytes, filename = generate_presupuesto_excel(payload)
    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"No fue posible generar el archivo Excel: {exc}"
        ) from exc

    return Response(
        content=file_bytes,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
