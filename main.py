from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
import models,schemas,crud
from database import engine,SessionLocal

models.Base.metadata.create_all(bind=engine)

app=FastAPI()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/expenses",response_model=schemas.ExpenseOut)
def create(expense:schemas.ExpenseCreate,db:Session=Depends(get_db)):
    return crud.create_expense(db,expense)

@app.get("/expenses",response_model=list[schemas.ExpenseOut])
def read_all(db:Session=Depends(get_db)):
    return crud.get_expenses(db)

@app.delete("/expenses/{expense_id}")
def delete(expense_id:int,db:Session=Depends(get_db)):
    return crud.delete_expense(db,expense_id)