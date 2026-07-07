from sqlalchemy import Column, Integer, String, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from .database import Base # Importa a Base que criamos

# Modelo da tabela "ItemPedido"
# Este modelo NÃO é o do Pydantic, é o do SQLAlchemy
class ItemPedidoDB(Base):
    __tablename__ = "itens_pedido" # Nome real da tabela no banco

    id = Column(Integer, primary_key=True, index=True)
    produto_id = Column(String, index=True)
    quantidade = Column(Integer)
    
    # Chave estrangeira para ligar o item ao seu pedido
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    
    # Cria a relação: "este item pertence a um 'Pedido'"
    pedido = relationship("PedidoDB", back_populates="itens")


# Modelo da tabela "Pedido"
class PedidoDB(Base):
    __tablename__ = "pedidos" # Nome real da tabela no banco

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    cliente_nome = Column(String, nullable=True)
    endereco_entrega = Column(String, nullable=True)
    
    # Cria a relação: "este pedido possui múltiplos 'Itens'"
    itens = relationship("ItemPedidoDB", back_populates="pedido", cascade="all, delete-orphan")