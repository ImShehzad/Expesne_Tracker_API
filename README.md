# 💰 Expense Tracker API

A secure and scalable Expense Tracker REST API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**. The application allows users to securely manage their expenses, authenticate using JWT, and view a financial summary based on their salary and expenses.

---

## 🚀 Features

- User Registration
- Secure Login with JWT Authentication
- Password Hashing using bcrypt
- Expense Management (Create, Read, Update, Delete)
- Current User Authentication
- Salary Management
- Financial Summary
- PostgreSQL Database
- SQLAlchemy ORM
- Alembic Database Migrations
- Environment Variable Configuration
- RESTful API Design

---

## 🛠 Tech Stack

- FastAPI
- Python
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- JWT Authentication
- OAuth2 Password Flow
- Passlib (bcrypt)
- python-dotenv

---

## 📂 Project Structure

```text
expense_tracker/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── oauth2.py
├── config.py
├── shutils.py
├── alembic.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔐 Authentication

This project uses:

- JWT (JSON Web Token)
- OAuth2 Password Flow
- Password Hashing (bcrypt)

Protected endpoints require:

```
Authorization: Bearer <your_access_token>
```

---

## 📌 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/register` | Register a new user |
| POST | `/login` | Login and generate JWT Token |

### Expenses

| Method | Endpoint |
|---------|----------|
| POST | `/expenses` |
| GET | `/expenses` |
| GET | `/expenses/{id}` |
| PUT | `/expenses/{id}` |
| DELETE | `/expenses/{id}` |

### Summary

| Method | Endpoint |
|---------|----------|
| GET | `/summary` |

---

## 📊 Summary Response

Example

```json
{
    "total_income": 50000,
    "total_expense": 18000,
    "balance": 32000,
    "status": "Healthy"
}
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/ImShehzad/expense-tracker-api.git
```

Move into the project directory

```bash
cd expense-tracker-api
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file.

```env
DATABASE_URL=your_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🗄 Database Migration

Create Migration

```bash
alembic revision --autogenerate -m "migration message"
```

Apply Migration

```bash
alembic upgrade head
```

Rollback Migration

```bash
alembic downgrade -1
```

---

## ▶️ Run the Server

```bash
uvicorn main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 📈 Future Improvements

- Expense Categories Analytics
- Monthly Reports
- Budget Limits
- Expense Charts
- React Frontend
- Docker Support
- CI/CD Pipeline

---

## 👨‍💻 Author

**Muhammad Shehzad**

Software Engineer

Backend Developer | FastAPI | PostgreSQL | SQLAlchemy