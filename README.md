# Smart Token API

Clinic aur hospital ke liye queue management API. Patient ko token number, apni baari aur waiting time ka andaza milta hai.

## Problem

Clinics aur hospitals mein patients ko apni baari aur expected waiting time ka sahi andaza nahi hota. Agar doctor late ho jaye to poora schedule kharab ho jata hai aur patients ko khabar nahi hoti.

## Solution

Patient token leta hai aur dekh sakta hai:
- Us se pehle kitne log hain
- Taqreeban kitni der wait karna hoga

Doctor late ho to delay mark kar sakta hai, aur sab patients ka wait time khud update ho jata hai.

## Tech Stack

- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy + Alembic
- Poetry (dependency management)

## Setup

```bash
git clone https://github.com/hussnainsaeed515/customer_support_api
cd customer_support_api
poetry install
poetry run uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs
