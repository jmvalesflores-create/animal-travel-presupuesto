from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field, model_validator


class PresupuestoRequest(BaseModel):
    cliente: str = Field(min_length=1, max_length=120)
    contacto: Optional[str] = Field(default=None, max_length=120)
    fecha: date
    descripcion: str = Field(min_length=1, max_length=500)
    subtotal: Decimal = Field(ge=0)
    iva: Decimal = Field(ge=0)
    total: Decimal = Field(ge=0)

    @model_validator(mode="after")
    def validate_totals(self) -> "PresupuestoRequest":
        expected_total = self.subtotal + self.iva
        # Tolerancia para evitar rechazos por representacion decimal del cliente.
        if abs(self.total - expected_total) > Decimal("0.01"):
            raise ValueError("El total debe ser igual a subtotal + iva.")
        return self
