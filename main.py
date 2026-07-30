from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import func

from auth import hash_password, verify_password, create_access_token, verify_token
from database import SessionLocal
import models, schemas

#models.Base.metadata.create_all(bind=engine)
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {
        "message": "Welcome to Expense Tracker API Successfully connected with postgres"
    }


@app.post("/register", response_model=schemas.userResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.userCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # ✅ Using your preferred hash tool consistently
    hashed_password = hash_password(user.password)
    new_user = models.User(
        email=user.email,
        password=hashed_password,
        salary= user.salary
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/login", response_model=schemas.Token, status_code=status.HTTP_200_OK)
def login_user(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # OAuth2PasswordRequestForm uses 'username' field to capture the incoming email string
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")

    if not verify_password(user_credentials.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")

    # ✅ FIXED: Called create_access_token directly from your auth module import
    access_token = create_access_token(data={"user_id": user.id})

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

@app.post("/expense", response_model=schemas.ExpenseResponse, status_code=status.HTTP_201_CREATED)
def create_expense(
    expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db),
    # ✅ FIXED: Corrected syntax structure and module reference
    current_user: models.User = Depends(verify_token)  # Use your actual token verification function name here
):
    # ✅ FIXED: Correct Pydantic v2 dictionary extraction method
    new_expense = models.Expense(
        owner_id=current_user.id,
        **expense.model_dump()
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense

@app.get("/expenses", response_model=list[schemas.ExpenseResponse], status_code=status.HTTP_200_OK)
def get_expenses(db: Session = Depends(get_db),
                 current_user: models.User = Depends(verify_token)):
    expenses = (
        db.query(models.Expense).filter(models.Expense.owner_id == current_user.id).all()
    )
    return expenses

@app.get("/expense/{expense_id}", response_model=schemas.ExpenseResponse, status_code=status.HTTP_200_OK)
def get_expense(expense_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(verify_token)):
    expense = (
        db.query(models.Expense).filter(models.Expense.id == expense_id, models.Expense.owner_id == current_user.id).first()
    )
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    return expense

@app.put("/expense/{expense_id}", response_model=schemas.ExpenseResponse, status_code=status.HTTP_200_OK)
def update_expense(expense_id: int, updated_expense: schemas.ExpenseUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(verify_token)):
    expense_query = (
        db.query(models.Expense).filter(models.Expense.id == expense_id, models.Expense.owner_id == current_user.id)
    )
    expense = expense_query.first()
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")

    expense_query.update(
        updated_expense.model_dump(),
        synchronize_session=False
    )
    db.commit()
    return expense_query.first()

@app.delete("/expense/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(verify_token)):
    expense_query = (
        db.query(models.Expense).filter(models.Expense.id == expense_id, models.Expense.owner_id == current_user.id)
    )
    expense = expense_query.first()
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    expense_query.delete(synchronize_session=False)
    db.commit()
    return None

@app.get("/summarry", status_code=status.HTTP_200_OK)
def get_summary(db: Session = Depends(get_db), current_user: models.User = Depends(verify_token)):

    total_income = current_user.salary

    total_expense = (
        db.query(func.sum(models.Expense.amount)).filter(models.Expense.owner_id == current_user.id).scalar()
    ) or 0

    balance = total_income - total_expense
    status = "Healthy" if balance >= 0 else "Over Budget"
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "status": status
    }