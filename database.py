from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Caminho do banco de dados SQLite
# "sqlite:///./database.db" significa:
# - usar SQLite
# - criar/usar o arquivo database.db na raiz do projeto
SQLALCHEMY_DATABASE_URL = "sqlite:///./database.db"

# Cria o "motor" de conexão com o banco de dados
# connect_args é necessário para evitar erro de múltiplas threads no SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Cria uma fábrica de sessões de banco de dados
# Cada requisição da API usa uma sessão diferente
sessionlocal = sessionmaker(
    autocommit=False,  # Controle manual do commit (mais seguro)
    autoflush=False,   # Não envia alterações automaticamente ao banco
    bind=engine        # Conecta essa sessão ao engine acima
)

# Base para criar os modelos (tabelas) com SQLAlchemy
# Todas as classes de modelo herdam dessa Base
base = declarative_base()

# Esse arquivo faz três coisas essenciais:
# 1. Conecta no banco SQLite
# 2. Cria sessões para usar o banco
# 3. Permite criar modelos (tabelas)


