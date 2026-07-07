from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Define a URL do banco de dados (neste caso, um arquivo SQLite chamado 'banco.db')
DATABASE_URL = "sqlite:///./banco.db"

# Cria a "engine" (motor) do SQLAlchemy
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False} 
)

# Cria uma fábrica de sessões (pense nisso como a "conexão" individual)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria uma classe Base que nossos modelos (tabelas) irão herdar
Base = declarative_base()