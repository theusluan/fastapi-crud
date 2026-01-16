from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, schemas, crud
from database import sessionlocal, engine

# Cria as tabelas no banco ao iniciar a aplicação
models.base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency: cria uma sessão de banco por requisição
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

# Endpoint para criar item (POST)
@app.post("/items/", response_model=schemas.Item)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    return crud.create_item(db, item)

# Endpoint para listar todos os itens (GET)
@app.get("/items/", response_model=list[schemas.Item])
def read_items(db: Session = Depends(get_db)):
    return crud.get_items(db)

# Endpoint para buscar item por ID (GET)
@app.get("/items/{item_id}", response_model=schemas.Item)
def read_item(item_id: int, db: Session = Depends(get_db)):
    db_item = crud.get_item(db, item_id)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")

    return db_item

# Endpoint para deletar item por ID (DELETE)
@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.delete_item(db, item_id)

    if item is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")

    return {"msg": "Item deletado com sucesso"}
