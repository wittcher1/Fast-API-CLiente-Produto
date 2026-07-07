# main.py
import uvicorn
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Importa tudo dos nossos novos arquivos
import models
import schemas
from database import SessionLocal, engine

# 1. Cria as tabelas no banco (APENAS se o Alembic não for usado)
# models.Base.metadata.create_all(bind=engine) # O Alembic agora cuida disso

app = FastAPI()

# 2. Injeção de Dependência: Nossa função "get_db"
# Isso entrega uma sessão do banco para a rota e fecha no final
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Rotas da API ---

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API de Pedidos com DB!"}

# Rota de CRIAR PEDIDO (totalmente refeita)
@app.post("/pedidos/", response_model=schemas.Pedido, status_code=201)
def criar_pedido(pedido: schemas.PedidoCreate, db: Session = Depends(get_db)):
    
    # 1. Cria o objeto PedidoDB (do SQLAlchemy)
    db_pedido = models.PedidoDB(
        cliente_nome=pedido.cliente_nome,
        endereco_entrega=pedido.endereco_entrega
    )
    
    # 2. Adiciona os itens ao pedido
    for item_schema in pedido.itens:
        db_item = models.ItemPedidoDB(
            **item_schema.model_dump(), # Pega produto_id e quantidade
            pedido=db_pedido # Associa o item ao pedido
        )
        db.add(db_item)

    # 3. Salva no banco
    db.add(db_pedido)
    db.commit()      # <-- Momento que SALVA no banco
    db.refresh(db_pedido) # <-- Pega os dados atualizados (como o ID)
    
    return db_pedido

# Rota de LER PEDIDO (totalmente refeita)
@app.get("/pedidos/{pedido_id}", response_model=schemas.Pedido)
def ler_pedido(pedido_id: int, db: Session = Depends(get_db)):
    
    # Busca o pedido no banco pelo ID
    db_pedido = db.query(models.PedidoDB).filter(models.PedidoDB.id == pedido_id).first()
    
    if db_pedido is None:
        raise HTTPException(status_code=404, detail="Pedido não foi encontrado")
        
    return db_pedido

# Rota de LER TODOS OS PEDIDOS (Nova)
@app.get("/pedidos/", response_model=List[schemas.Pedido])
def ler_todos_pedidos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    
    pedidos = db.query(models.PedidoDB).offset(skip).limit(limit).all()
    return pedidos

# --- (Para rodar com 'python main.py') ---
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)