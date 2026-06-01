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