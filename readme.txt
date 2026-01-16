# 📦 FastAPI CRUD com SQLite

Projeto de API REST desenvolvido com **FastAPI**, **SQLAlchemy** e **SQLite**, implementando um CRUD completo para gerenciamento de itens.

Este projeto foi desenvolvido como prática de backend e pode ser utilizado como base para desafios técnicos.

---

## 🚀 Tecnologias utilizadas

- Python 3.10+
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic

## 📂 Estrutura do projeto

crud/
│
├── main.py # Arquivo principal da aplicação (endpoints)
├── database.py # Configuração da conexão com o banco
├── models.py # Modelos das tabelas (SQLAlchemy)
├── schemas.py # Schemas de validação (Pydantic)
├── crud.py # Funções de acesso ao banco (camada de dados)
├── requirements.txt # Dependências do projeto
├── database.db # Banco de dados SQLite
└── venv/ # Ambiente virtual (não deve ser versionado)


---

## 🧠 Conceitos utilizados no projeto

- **API REST** com FastAPI  
- **CRUD** (Create, Read, Update, Delete)  
- **ORM com SQLAlchemy**  
- **Validação de dados com Pydantic**  
- **Injeção de dependência (Depends)**  
- **Ambiente virtual com venv**  
- **Documentação automática com Swagger**

---

## ⚙️ Ambiente e requisitos

### Pré-requisitos
Antes de rodar o projeto, você precisa ter instalado:

- Python 3.10 ou superior  