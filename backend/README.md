# Backend - Microservicio de Optimización de Portafolio

## Ejecutar localmente

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

- API Docs: http://localhost:8000/docs
- Healthcheck: http://localhost:8000/

## Pruebas

```bash
pip install pytest
pytest -q
```

## Docker

```bash
cd backend
docker build -t optimizador-backend .
docker run -p 8000:8000 optimizador-backend
```
