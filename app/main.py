from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.database import engine, Base, get_db
from app.models import Usuario, Produto
from app.schemas import (
    UsuarioCreate,
    Login,
    ProdutoCreate,
    ProdutoUpdate,
    EstoqueUpdate
)

app = FastAPI()

Base.metadata.create_all(bind=engine)

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)


@app.get("/")
def home():

    return {
        "mensagem": "API Raizes do Nordeste funcionando"
    }


@app.post("/usuarios")
def criar_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):

    usuario_existente = db.query(
        Usuario
    ).filter(
        Usuario.email == usuario.email
    ).first()

    if usuario_existente:

        return {
            "erro": "Este e-mail já está cadastrado"
        }

    senha_hash = pwd_context.hash(
        usuario.senha
    )

    novo_usuario = Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha=senha_hash,
        perfil=usuario.perfil
    )

    db.add(novo_usuario)

    db.commit()

    db.refresh(novo_usuario)

    return {
        "mensagem": "Usuario cadastrado com sucesso",
        "id": novo_usuario.id,
        "nome": novo_usuario.nome,
        "email": novo_usuario.email,
        "perfil": novo_usuario.perfil
    }


@app.get("/usuarios")
def listar_usuarios(
    email: str,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == email
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    if usuario.perfil != "ADMIN":

        return {
            "erro": "Apenas ADMIN pode listar usuários"
        }

    usuarios = db.query(
        Usuario
    ).all()

    resultado = []

    for item in usuarios:

        resultado.append({
            "id": item.id,
            "nome": item.nome,
            "email": item.email,
            "perfil": item.perfil
        })

    return resultado


@app.get("/usuarios/{id}")
def buscar_usuario(
    id: int,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.id == id
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    return {
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email,
        "perfil": usuario.perfil
    }


@app.post("/auth/login")
def login(
    dados: Login,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == dados.email
    ).first()

    if not usuario:

        return {
            "erro": "E-mail ou senha inválidos"
        }

    senha_valida = pwd_context.verify(
        dados.senha,
        usuario.senha
    )

    if not senha_valida:

        return {
            "erro": "E-mail ou senha inválidos"
        }

    return {
        "mensagem": "Login realizado com sucesso",
        "usuario": {
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email,
            "perfil": usuario.perfil
        }
    }


@app.post("/produtos")
def criar_produto(
    email: str,
    produto: ProdutoCreate,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == email
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    if usuario.perfil != "ADMIN":

        return {
            "erro": "Somente ADMIN pode cadastrar produtos"
        }

    novo_produto = Produto(
        nome=produto.nome,
        descricao=produto.descricao,
        preco=produto.preco,
        estoque=produto.estoque
    )

    db.add(novo_produto)

    db.commit()

    db.refresh(novo_produto)

    return {
        "mensagem": "Produto cadastrado",
        "produto": {
            "id": novo_produto.id,
            "nome": novo_produto.nome,
            "preco": novo_produto.preco
        }
    }


@app.get("/produtos")
def listar_produtos(
    db: Session = Depends(get_db)
):

    produtos = db.query(
        Produto
    ).all()

    resultado = []

    for produto in produtos:

        resultado.append({
            "id": produto.id,
            "nome": produto.nome,
            "descricao": produto.descricao,
            "preco": produto.preco,
            "estoque": produto.estoque
        })

    return resultado


@app.get("/produtos/{id}")
def buscar_produto(
    id: int,
    db: Session = Depends(get_db)
):

    produto = db.query(
        Produto
    ).filter(
        Produto.id == id
    ).first()

    if not produto:

        return {
            "erro": "Produto não encontrado"
        }

    return {
        "id": produto.id,
        "nome": produto.nome,
        "descricao": produto.descricao,
        "preco": produto.preco,
        "estoque": produto.estoque
    }


@app.put("/produtos/{id}")
def atualizar_produto(
    id: int,
    email: str,
    dados: ProdutoUpdate,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == email
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    if usuario.perfil != "ADMIN":

        return {
            "erro": "Somente ADMIN pode atualizar produtos"
        }

    produto = db.query(
        Produto
    ).filter(
        Produto.id == id
    ).first()

    if not produto:

        return {
            "erro": "Produto não encontrado"
        }

    produto.nome = dados.nome
    produto.descricao = dados.descricao
    produto.preco = dados.preco
    produto.estoque = dados.estoque

    db.commit()

    return {
        "mensagem": "Produto atualizado com sucesso"
    }

@app.delete("/produtos/{id}")
def deletar_produto(
    id: int,
    email: str,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == email
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    if usuario.perfil != "ADMIN":

        return {
            "erro": "Somente ADMIN pode excluir produtos"
        }

    produto = db.query(
        Produto
    ).filter(
        Produto.id == id
    ).first()

    if not produto:

        return {
            "erro": "Produto não encontrado"
        }

    db.delete(
        produto
    )

    db.commit()

    return {
        "mensagem": "Produto removido com sucesso"
    }

@app.patch("/produtos/{id}/estoque")
def atualizar_estoque(
    id: int,
    email: str,
    dados: EstoqueUpdate,
    db: Session = Depends(get_db)
):

    usuario = db.query(
        Usuario
    ).filter(
        Usuario.email == email
    ).first()

    if not usuario:

        return {
            "erro": "Usuário não encontrado"
        }

    if usuario.perfil != "ADMIN":

        return {
            "erro": "Somente ADMIN pode alterar estoque"
        }

    produto = db.query(
        Produto
    ).filter(
        Produto.id == id
    ).first()

    if not produto:

        return {
            "erro": "Produto não encontrado"
        }

    produto.estoque = dados.quantidade

    db.commit()

    return {
        "mensagem": "Estoque atualizado",
        "estoque": produto.estoque
    }

@app.get("/estoque")
def listar_estoque_baixo(
    db: Session = Depends(get_db)
):

    produtos = db.query(
        Produto
    ).filter(
        Produto.estoque < 5
    ).all()

    resultado = []

    for produto in produtos:

        resultado.append({
            "id": produto.id,
            "nome": produto.nome,
            "estoque": produto.estoque
        })

    return resultado
