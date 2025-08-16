from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Any
from models import Entrada, Salida
from optimizer import knapsack

app = FastAPI(
    title="Microservicio de Optimización de Portafolio",
    version="1.0.0",
    description="Optimiza la selección de proyectos para maximizar la ganancia sin exceder el presupuesto (0/1 Knapsack)."
)

# CORS para permitir llamadas desde cualquier frontend (ajusta en producción)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["healthcheck"])
def healthcheck() -> dict[str, Any]:
    return {"status": "ok"}

@app.post("/optimizar", response_model=Salida, tags=["optimizar"])
def optimizar(entrada: Entrada) -> Salida:
    # Validaciones adicionales
    if entrada.capacidad < 0:
        raise HTTPException(status_code=400, detail="La capacidad no puede ser negativa.")
    for obj in entrada.objetos:
        if obj.peso < 0 or obj.ganancia < 0:
            raise HTTPException(status_code=400, detail="peso/ganancia deben ser >= 0.")
    if len(entrada.objetos) == 0:
        # Respuesta válida pero vacía
        return Salida(seleccionados=[], ganancia_total=0, peso_total=0)

    seleccionados, ganancia_total, peso_total = knapsack(entrada.capacidad, [o.model_dump() for o in entrada.objetos])

    return Salida(seleccionados=seleccionados, ganancia_total=ganancia_total, peso_total=peso_total)
