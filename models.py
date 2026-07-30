from sqlalchemy import Column, INTEGER, String, Float, ForeignKey, DateTime, Integer, Boolean, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(INTEGER, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    salary = Column(Float, nullable=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    expenses = relationship("Expense", back_populates="owner")

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(INTEGER, primary_key=True, index=True)
    title = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    type = Column(String, nullable=False)
    description = Column(String, nullable=False)

    expense_date = Column(Date, nullable=False)
    payment_method = Column(String, nullable=False)
    is_recurring = Column(Boolean, default=False)

    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    owner = relationship("User", back_populates="expenses")