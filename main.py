from fastapi import FastAPI
from pydantic import BaseModel
from tinydb import TinyDB, Query

app = FastAPI()

# Inizializza il database (crea db.json se non esiste)
db = TinyDB("db.json")
nomi_table = db.table("nomi")

class NomePostRequest(BaseModel):
    nome: str


@app.post('/nome')
def post_nome(nomeReq: NomePostRequest):
    nomi_table.insert({"nome": nomeReq.nome})
    return {"status": "added", "nome": nomeReq.nome}


@app.get('/nome')
def get_nome():
    return [item["nome"] for item in nomi_table.all()]


@app.delete('/nome/{nome}')
def delete_nome(nome: str):
    Nome = Query()
    result = nomi_table.remove(Nome.nome == nome)

    if result:
        return {"status": "deleted", "nome": nome}
    else:
        return {"status": "not found", "nome": nome}


@app.get("/")
def saluta():
    return {"text": "ciao"}