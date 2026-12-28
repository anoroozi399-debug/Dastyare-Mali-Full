
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import schemas

app = FastAPI(
    title="Personal Finance Assistant",
    description="Smart personal expense management",
    version="0.1.0"
)

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/expenses")
def create_expense(expense: schemas.ExpenseCreate):
    return {
        "message": "Storage is currently disabled.",
        "expense_received": {
            "title": expense.title,
            "amount": expense.amount,
            "category": expense.category
        }
    }


@app.get("/expenses")
def get_expenses():
    return []

