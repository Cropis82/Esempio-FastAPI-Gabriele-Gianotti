from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class NomePostRequest(BaseModel):
    nome: str

nomi = []

@app.post('/nome')
def post_nome(nomeReq: NomePostRequest):
    nomi.append(nomeReq.nome)

@app.get('/nome')
def get_nome():
    return nomi

@app.delete('/nome/{nome}')
def delete_nome(nome: str):
    try:
        nomi.remove(nome)
        return {"status": "deleted", "nome": nome}
    except ValueError:
        # name not found
        return {"status": "not found", "nome": nome}

@app.get("/")
def saluta():
    return {"text":"ciao"}

