# Proyecto: Microservicio de Optimización de Portafolio (Examen Final)

Este repositorio contiene:

- **Backend (FastAPI, Python)**: endpoint `POST /optimizar` que resuelve 0/1 Knapsack con Programación Dinámica.
- **Frontend (Vanilla JS + Bootstrap)**: formulario dinámico y visualización de resultados en una card, con gráfico opcional.
- **Postman**: colección para probar el endpoint.
- **Dockerfiles**: para backend y frontend.
- **Pruebas**: unitarias para los casos de éxito del enunciado.

## Estructura

```
examen-final/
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

## Ejecución con Docker

### Backend

Estando en la carpeta backend:
```bash
cd backend
```

Construir la imagen:
```bash
docker build -t optimizador-backend .
```

Ejecutar el contenedor:
```bash
docker run -d -p 8000:8000 optimizador-backend
```

Abre en navegador:  
[http://localhost:8000/docs](http://localhost:8000/docs)

---

### Frontend

Cuando acabes con el backend, ve a la carpeta frontend:
```bash
cd ../frontend
```

Construir imagen:
```bash
docker build -t optimizador-frontend .
```

Ejecutar contenedor:
```bash
docker run -d -p 8080:80 optimizador-frontend
```

Abre en navegador:  
[http://localhost:8080](http://localhost:8080)


## Ejemplos en Postman

Importa `postman_collection.json` y prueba `POST /optimizar`.
