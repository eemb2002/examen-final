from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_case_exito_1():
    payload = {
        "capacidad": 10000,
        "objetos": [
            {"nombre": "Fondo_A", "peso": 2000, "ganancia": 1500},
            {"nombre": "Fondo_B", "peso": 4000, "ganancia": 3500},
            {"nombre": "Fondo_C", "peso": 5000, "ganancia": 4000},
            {"nombre": "Fondo_D", "peso": 3000, "ganancia": 2500},
            {"nombre": "Fondo_E", "peso": 1500, "ganancia": 1800},
        ],
    }
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert set(data["seleccionados"]) == set(["Fondo_B", "Fondo_C", "Fondo_E"])
    assert data["ganancia_total"] == 9300
    assert data["peso_total"] == 10000

def test_case_exito_2():
    payload = {
        "capacidad": 8000,
        "objetos": [
            {"nombre": "Acción_X", "peso": 1000, "ganancia": 800},
            {"nombre": "Acción_Y", "peso": 2500, "ganancia": 2200},
            {"nombre": "Acción_Z", "peso": 3000, "ganancia": 2800},
            {"nombre": "Bono_P", "peso": 4000, "ganancia": 3000},
            {"nombre": "Bono_Q", "peso": 1500, "ganancia": 1200},
        ],
    }
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert set(data["seleccionados"]) == set(["Acción_Y", "Acción_Z", "Bono_Q"])
    assert data["ganancia_total"] == 6200
    assert data["peso_total"] == 7000

def test_case_exito_3():
    payload = {
        "capacidad": 5000,
        "objetos": [
            {"nombre": "Cripto_1", "peso": 500, "ganancia": 700},
            {"nombre": "Cripto_2", "peso": 800, "ganancia": 1000},
            {"nombre": "ETF_1", "peso": 1500, "ganancia": 1300},
            {"nombre": "ETF_2", "peso": 2000, "ganancia": 1800},
            {"nombre": "NFT_Alpha", "peso": 3000, "ganancia": 2500},
        ],
    }
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert set(data["seleccionados"]) == set(["Cripto_1", "Cripto_2", "ETF_2", "ETF_1"])
    assert data["ganancia_total"] == 4800
    assert data["peso_total"] == 5000

def test_capacidad_cero():
    payload = {"capacidad": 0, "objetos": [{"nombre": "A", "peso": 0, "ganancia": 10}]}
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    # Puede incluir elementos con peso 0
    assert data["ganancia_total"] == 10
    assert data["peso_total"] == 0

def test_errores_validacion():
    payload = {"capacidad": -1, "objetos": []}
    r = client.post("/optimizar", json=payload)
    assert r.status_code in (400, 422)
