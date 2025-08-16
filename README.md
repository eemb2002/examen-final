# Proyecto: Microservicio de Optimización de Portafolio (Examen Final)

Este repositorio contiene:

- **Backend (FastAPI, Python)**: endpoint `POST /optimizar` que resuelve 0/1 Knapsack con Programación Dinámica.
- **Frontend (Vanilla JS + Bootstrap)**: formulario dinámico y visualización de resultados en una card, con gráfico opcional.
- **Postman**: colección para probar el endpoint.
- **Dockerfiles**: para backend y frontend.
- **Pruebas**: unitarias para los casos de éxito del enunciado.

## Estructura

```
optimizador_portafolio/
  backend/
    main.py
    models.py
    optimizer.py
    requirements.txt
    Dockerfile
    tests/test_examples.py
  frontend/
    index.html
    script.js
    Dockerfile
  postman_collection.json
  README.md
```

## Cómo ejecutar

### Opción A: Rápida (solo backend) 
1. **Backend**
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```
   - Docs: http://localhost:8000/docs

2. **Frontend (abrir archivo)**  
   Abre `frontend/index.html` en tu navegador y usa `http://localhost:8000` como backend.

### Opción B: Docker

**Backend**:
```bash
cd backend
docker build -t optimizador-backend .
docker run -p 8000:8000 optimizador-backend
```

**Frontend**:
```bash
cd frontend
docker build -t optimizador-frontend .
docker run -p 8080:80 optimizador-frontend
```
- Abre: http://localhost:8080

## Pruebas

```bash
cd backend
pip install pytest
pytest -q
```

## Ejemplos en Postman

Importa `postman_collection.json` y prueba `POST /optimizar`.
