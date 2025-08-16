from pydantic import BaseModel, Field, conint
from typing import List

class Objeto(BaseModel):
    nombre: str = Field(..., min_length=1, description="Nombre del proyecto/inversión")
    peso: conint(ge=0) = Field(..., description="Costo requerido (entero, >=0)")
    ganancia: conint(ge=0) = Field(..., description="Beneficio esperado (entero, >=0)")

class Entrada(BaseModel):
    capacidad: conint(ge=0) = Field(..., description="Límite presupuestario total")
    objetos: List[Objeto] = Field(..., min_length=0, description="Lista de proyectos/inversiones")

class Salida(BaseModel):
    seleccionados: List[str]
    ganancia_total: int
    peso_total: int
