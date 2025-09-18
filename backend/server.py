from fastapi import FastAPI, HTTPException
from datetime import date
import db_helper
from typing import List
from pydantic import BaseModel
from logging_setup import setup_logger

logger = setup_logger('server_logger')

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

app = FastAPI()

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    logger.info(f"Fetching expenses for date: {expense_date}")
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    if expenses is None:
        logger.error(f"Error fetching expenses for date: {expense_date}")
        raise HTTPException(status_code=500, detail="Error fetching expenses")
    logger.info(f"Fetched {len(expenses)} expenses for date: {expense_date}")
    return expenses

@app.delete("/expenses/{expense_date}")
def delete_expenses(expense_date: date):
    logger.info(f"Deleting expenses for date: {expense_date}")
    rows_deleted = db_helper.delete_expense_for_date(expense_date)
    if rows_deleted == 0:
        logger.warning(f"No expenses found for date: {expense_date}")
        raise HTTPException(status_code=404, detail="No expenses found for the specified date")
    logger.info(f"Deleted {rows_deleted} expenses for date: {expense_date}")
    return {"message": f"{rows_deleted} expense(s) deleted"}

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses: List[Expense]):
    logger.info(f"Adding or updating expenses for date: {expense_date}")
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)
    logger.info(f"Expenses added/updated for date: {expense_date}")
    return {"message": "Expenses added or updated successfully"}

@app.post("/analytics/")
def get_expense_summary(date_range: DateRange):
    logger.info(f"Fetching expense summary from {date_range.start_date} to {date_range.end_date}")
    summary = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if summary is None:
        raise HTTPException(status_code=500, detail="Error fetching expense summary")
    total_expense = sum(item['total'] for item in summary)
    breakdown = {}
    for item in summary:
        percentage = (item['total'] / total_expense * 100) if total_expense > 0 else 0
        breakdown[item['category']] = {
            "total": item['total'],
            "percentage": percentage
        }
        logger.info(f"Category: {item['category']}, Total: {item['total']}, Percentage: {percentage}")
    logger.info(f"Expense summary fetched successfully")
    return breakdown

@app.get("/monthly_summary/")
def get_analytics():
    logger.info("Fetching monthly expense summary")
    monthly_summary = db_helper.fetch_monthly_expense_summary()
    if monthly_summary is None:
        logger.error("Failed to retrieve monthly expense summary from the database.")
        raise HTTPException(status_code=500, detail="Failed to retrieve monthly expense summary from the database.")
    logger.info("Monthly expense summary fetched successfully")
    return monthly_summary

# Command to run the server:
# uvicorn server:app --reload



