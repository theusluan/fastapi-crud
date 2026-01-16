from sqlalchemy.orm import Session
import models, schemas

# Cria um novo item no banco
def create_item(db: Session, item: schemas.ItemCreate):
    # Cria objeto do modelo
    db_item = models.Item(
        title=item.title,
        description=item.description
    )

    # Adiciona ao banco
    db.add(db_item)

    # Salva de fato no banco
    db.commit()

    # Atualiza o objeto com os dados do banco (ex: id)
    db.refresh(db_item)

    return db_item

# Retorna todos os itens
def get_items(db: Session):
    return db.query(models.Item).all()

# Retorna um item específico pelo ID
def get_item(db: Session, item_id: int):
    return db.query(models.Item)\
             .filter(models.Item.id == item_id)\
             .first()

# Remove um item pelo ID
def delete_item(db: Session, item_id: int):
    item = get_item(db, item_id)

    if item:
        db.delete(item)
        db.commit()

    return item

      ## TESTE MANUAL ##
# if __name__ == "__main__":
#    from database import sessionlocal
#
#    db = sessionlocal()
#
    # Teste de criação.

#    novo_item = create_item(db, item=schemas.ItemCreate(
#        title = "Teste",
#        description="Item de teste"
#    ))
# print("Criado", novo_item)
#
    # Teste de listagem.
# itens = get_items(db)
# print("Todos os itens", itens)

    # Teste de busca por ID.
# item = get_item(db, novo_item.id)
# print("Imten encontrado", item)

    # Teste de delete.
# deletado = delete_item(db, novo_item.id)
# print("Item deletado:", deletado)

