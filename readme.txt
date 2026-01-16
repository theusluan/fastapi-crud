GUIA PASSO A PASSO – RODAR O PROJETO FASTAPI CRUD DO ZERO


1) PRÉ-REQUISITOS

Antes de começar, é necessário ter instalado na máquina:

- Python 3.10 ou superior
  Verificar com:
  python --version

- VS Code (ou outro editor de código)
- Terminal (PowerShell, CMD ou terminal do VS Code)



2) ABRIR O PROJETO

Abra o VS Code
Clique em: Arquivo > Abrir Pasta
Selecione a pasta do projeto (exemplo: crud)



3) ABRIR O TERMINAL NO VS CODE

No VS Code:
Terminal > Novo Terminal
Ou use o atalho: Ctrl + `



4) CRIAR O AMBIENTE VIRTUAL (venv)

Dentro da pasta do projeto, execute:

python -m venv venv

Isso criará uma pasta chamada "venv", que contém o ambiente isolado do projeto.



5) ATIVAR O AMBIENTE VIRTUAL

No Windows (PowerShell):

.\venv\Scripts\Activate.ps1

Se funcionou corretamente, o terminal ficará assim:

(venv) C:\Users\MTX\Desktop\crud>



6) INSTALAR AS DEPENDÊNCIAS DO PROJETO

Com o venv ativado, execute:

pip install -r requirements.txt

Isso instalará:
- fastapi
- uvicorn
- sqlalchemy
- pydantic
e demais dependências do projeto.



7) RODAR A APLICAÇÃO

Ainda com o venv ativado, execute:

uvicorn main:app --reload

Se tudo estiver correto, aparecerá algo como:

Uvicorn running on http://127.0.0.1:8000



8) ACESSAR A APLICAÇÃO NO NAVEGADOR

Abra o navegador e acesse:

API rodando:
http://127.0.0.1:8000

Documentação interativa (Swagger):
http://127.0.0.1:8000/docs



9) TESTAR OS ENDPOINTS

Dentro do /docs você pode:

- Criar item (POST /items/)
- Listar itens (GET /items/)
- Buscar item por id (GET /items/{id})
- Deletar item (DELETE /items/{id})

Exemplo de JSON para criar item:

{
  "title": "Meu item",
  "description": "Descrição do item"
}



10) BANCO DE DADOS

O banco utilizado é SQLite.
Ele fica salvo no arquivo:

database.db

Esse arquivo pode ser aberto com:
- DBeaver
- DB Browser for SQLite

Dentro dele existe a tabela:
items



11) ENCERRAR A APLICAÇÃO

Para parar o servidor:
Pressione CTRL + C no terminal.



12) ERROS COMUNS

Erro: app não encontrado
- Confirme que existe:
  app = FastAPI()
- Confirme que o arquivo se chama main.py

Erro: venv não ativa
- Confirme que a pasta venv existe
- Confirme que o comando está sendo rodado dentro da pasta do projeto



FIM DO GUIA


Projeto desenvolvido para fins de estudo com:
FastAPI + SQLAlchemy + SQLite + venv
