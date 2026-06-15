# API Raízes do Nordeste

## Descrição

Projeto desenvolvido para a disciplina Projeto Multidisciplinar – Trilha Back-End.

Esta API simula funcionalidades básicas para uma rede de produtos alimentícios, permitindo:

* Cadastro de usuários
* Login de usuários
* Controle de acesso por perfil (ADMIN / CLIENTE)
* Cadastro de produtos
* Consulta de produtos
* Atualização de produtos
* Controle de estoque
* Consulta de estoque baixo

---

## Tecnologias utilizadas

* Python 3.11
* FastAPI
* SQLAlchemy
* SQLite
* Passlib
* Uvicorn
* Swagger (OpenAPI)
* Postman

---

## Estrutura do projeto

raizes-nordeste-api/

├── app/

│ ├── database.py

│ ├── main.py

│ ├── models.py

│ ├── schemas.py

│

├── database.db

├── requirements.txt

├── README.md

├── raizes_nordeste_postman_collection.json


---

## Instalação

Criar ambiente virtual:

```bash
python -m venv venv
```

Ativar ambiente:

Windows:

```bash
venv\Scripts\activate
```

Instalar dependências:

```bash
pip install -r requirements.txt
```

---

## Executando o projeto

Rodar servidor:

```bash
uvicorn app.main:app --reload
```

API disponível em:

```text
http://127.0.0.1:8000
```

---

## Documentação Swagger

Abrir:

```text
http://127.0.0.1:8000/docs
```

Documentação automática dos endpoints.

---

## Banco de dados

Banco utilizado:

SQLite

Arquivo:

```text
database.db
```

Persistência realizada utilizando SQLAlchemy ORM.

---

## Testes

Os testes foram executados utilizando Postman.

Coleção incluída no repositório:

```text
raizes_nordeste_postman_collection.json
```

Cenários testados:

* Login válido
* Login inválido
* Criar produto
* Listar produtos
* Buscar produto
* Atualizar produto
* Atualizar estoque
* Consultar estoque baixo
* Validação de permissão
* Produto inexistente

---

## Autenticação e Segurança

Implementações realizadas:

Hash de senha utilizando Passlib (pbkdf2_sha256)
Controle de acesso baseado em perfil (ADMIN / CLIENTE)
Validação de permissões em operações administrativas

---

## Autor

Projeto desenvolvido para a disciplina Projeto Multidisciplinar – Trilha Back-End.
