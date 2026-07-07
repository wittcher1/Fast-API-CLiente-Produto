from pydantic import BaseModel
from typing import List, Optional

# --- Schemas para Itens ---

# Schema base para ItemPedido (usado na criação)
class ItemPedidoBase(BaseModel):
    produto_id: str
    quantidade: int

    # Validação de lógica (exemplo da nossa conversa)
    @model_validator(mode='after')
    def validar_quantidade(self) -> 'ItemPedidoBase':
        if self.quantidade <= 0:
            raise ValueError("A quantidade deve ser positiva")
        return self

# Schema para criação (herda do Base)
class ItemPedidoCreate(ItemPedidoBase):
    pass

# Schema para leitura (o que a API retorna)
class ItemPedido(ItemPedidoBase):
    id: int
    pedido_id: int

    class Config:
        orm_mode = True # Novo: permite que o Pydantic leia dados do SQLAlchemy

# --- Schemas para Pedidos ---

# Schema base para Pedido
class PedidoBase(BaseModel):
    cliente_nome: Optional[str] = None
    endereco_entrega: Optional[str] = None

# Schema para criação (recebe uma lista de itens)
class PedidoCreate(PedidoBase):
    itens: List[ItemPedidoCreate] # Recebe uma lista de itens

# Schema para leitura (retorna uma lista de itens)
class Pedido(PedidoBase):
    id: int
    itens: List[ItemPedido] = [] # Retorna uma lista de itens

    class Config:
        orm_mode = True # Novo: permite que o Pydantic leia dados do SQLAlchemy