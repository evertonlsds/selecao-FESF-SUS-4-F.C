from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

db_pacientes = []

class Paciente(BaseModel):
    nome: str
    sintomas: str
    nivel_sintoma: int  

@app.post("/pacientes/", status_code=201)
def criar_paciente(paciente: Paciente):
    if paciente.nivel_sintoma not in [1, 2]:
        raise HTTPException(status_code=400, detail="Nível de sintoma inválido. Use 1 ou 2.")
    
    db_pacientes.append(paciente.dict())
    return paciente

@app.get("/pacientes/")
def listar_pacientes():
    return db_pacientes