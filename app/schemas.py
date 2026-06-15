from pydantic import BaseModel, EmailStr, Field


class UsuarioCreate(BaseModel):

    nome: str
    email: EmailStr
    senha: str
    perfil: str = "CLIENTE"


class Login(BaseModel):

    email: EmailStr
    senha: str


class ProdutoCreate(BaseModel):

    nome: str
    descricao: str
    preco: float = Field(
        gt=0
    )

    estoque: int = Field(
        ge=0
    )


class ProdutoUpdate(BaseModel):

    nome: str
    descricao: str

    preco: float = Field(
        gt=0
    )

    estoque: int = Field(
        ge=0
    )


class EstoqueUpdate(BaseModel):

    quantidade: int = Field(
        ge=0
    )