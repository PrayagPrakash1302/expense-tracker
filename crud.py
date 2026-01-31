from sqlalchemy.orm import Session
import models,schemas

def create_expense(db:Session,expense:schemas.ExpenseCreate):
    obj=models.Expense(**expense.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_expenses(db:Session):
    return db.query(models.Expense).all()

def delete_expense(db:Session,expense_id:int):
    exp=db.query(models.Expense).filter(models.Expense.id==expense_id).first()
    if exp:
        db.delete(exp)
        db.commit()
    return exp