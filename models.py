from sqlalchemy import Column, Integer, String
from database import base

# Classe que representa uma tabela no banco de dados
class Item(base):
    # Nome da tabela no banco
    __tablename__ = "items"

    # Coluna ID (chave primária)
    id = Column(Integer, primary_key=True, index=True)

    # Coluna título (texto)
    title = Column(String, index=True)

    # Coluna descrição (texto)
    description = Column(String)


    ## TESTE MANUAL ##
# if __name__ == "__main__":
#
 #   # 1. Criar a tabela no banco.
  #  base.metadata.create_all(bind=engine)
   # print("Tabela criada com sucesso")
#
 #   # 2. Abrir a sessão.
  #  db = sessionlocal()
#
 #   # 3. Criar um item de teste.
# item = Item(title="Teste", description="Primeiro item no banco")
# db.add(item)
# db.commit()

    # 4. Buscar do banco.
# items = db.query(Item).all()
# print("Itens no banco:")
# for i in items:
#      print(i.id, i.title, i.description)
    
    # 5. Fechar a sessão.
#db.close()

