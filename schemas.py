from pydantic import BaseModel, EmailStr
from datetime import datetime, date
from typing import Optional

class userCreate(BaseModel):
    email: EmailStr
    password: str
    salary: float

class userResponse(BaseModel):
    id: int
    email: EmailStr
    password: str
    created_at: datetime
    salary: float

    class config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None

class ExpenseBase(BaseModel):
    title: str
    amount: float
    category: str
    type: str
    description: Optional[str] = None
    expense_date: date
    payment_method: str
    is_recurring: bool = False

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(ExpenseBase):
    pass

class ExpenseResponse(ExpenseBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    class config:
        from_attributes = True