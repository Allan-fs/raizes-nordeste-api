from fastapi import FastAPI
from app.database import engine, Base
import app.models
from app.schemas import UsuarioCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)

usuarios = []
proximo_id = 1


@app.get("/")
def home():
    return {"mensagem": "API Raizes do Nordeste funcionando"}


@app.post("/usuarios")
def criar_usuario(usuario: UsuarioCreate):
    global proximo_id

    novo_usuario = {
        "id": proximo_id,
        "nome": usuario.nome,
        "email": usuario.email
    }

    usuarios.append(novo_usuario)
    proximo_id += 1

    return {
        "mensagem": "Usuario cadastrado com sucesso",
        "usuario": novo_usuario
    }

@app.get("/usuarios")
def listar_usuarios():
    return usuarios