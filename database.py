from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Cria um arquivo chamado prompt_registry.db na sua pasta
SQLALCHEMY_DATABASE_URL = "sqlite:///./prompt_registry.db"

# Configura o "motor" do banco de dados
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Cria a sessão que usaremos para conversar com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para criarmos nossas tabelas depois
Base = declarative_base()