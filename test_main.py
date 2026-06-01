from fastapi.testclient import TestClient
from main import app, db_pacientes
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def limpar_banco():
    db_pacientes.clear()

def test_criar_paciente_sucesso():
    response = client.post("/pacientes/", json={
        "nome": "João da Silva",
        "sintomas": "Febre e tosse seca",
        "nivel_sintoma": 1
    })
    assert response.status_code == 201
    assert response.json()["nome"] == "João da Silva"

def test_criar_paciente_erro_validacao():
    response = client.post("/pacientes/", json={
        "nome": "Maria Souza",
        "sintomas": "Dor de cabeça",
        "nivel_sintoma": 3 
    })
    assert response.status_code == 400

def test_fluxo_integracao_completo():
    client.post("/pacientes/", json={
        "nome": "Carlos Emergência",
        "sintomas": "Corte profundo no braço",
        "nivel_sintoma": 2
    })
    
    response = client.get("/pacientes/")
    data = response.json()
    
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["nome"] == "Carlos Emergência"
    assert data[0]["nivel_sintoma"] == 2
    