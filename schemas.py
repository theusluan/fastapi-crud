from pydantic import BaseModel

# Classe base com campos comuns
class ItemBase(BaseModel):
    title: str
    description: str

# Schema usado ao criar um item (POST)
class ItemCreate(ItemBase):
    pass

# Schema usado ao retornar um item (GET)
class Item(ItemBase):
    id: int

    # Permite que o Pydantic leia objetos do SQLAlchemy
    class Config:
        orm_mode = True


    ## TESTE MANUAL ##
#if __name__ == "__main__":
        # Simulando dados que viriam de uma requisição.
#    dados_entrada = {
#        "title": "Meu primeiro item",
#        "description": "Testando o schema"
#   }
# item_create = ItemCreate(**dados_entrada)
# print("ItemCreate criado:", item_create)
#
# Simulando dados que viriam do banco (já com id)
# dados_banco = {
#    "id": 1,
 #   "title": "Item do Banco",
 #   "description": "Veio do SQLite"
#}

# item = Item(**dados_banco)
# print("Item com id:", item)

# Teste de erro (campo faltando)
# try:
#    ItemCreate(title="Sem description")
# except Exception as e:
#    print("Erro esperado", e)