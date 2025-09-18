# Unit tests for server.py
import pytest
from fastapi.testclient import TestClient
from backend.server import app
import json
import datetime

client = TestClient(app)
test_date = "2024-09-30"
invalid_date = "invalid-date"
valid_expenses = [
    {"amount": 10.5, "category": "Food", "notes": "Lunch"},
    {"amount": 20, "category": "Transport", "notes": "Taxi"},
    {"amount": 15, "category": "Entertainment", "notes": "Movie"}
]
invalid_expenses = [
    {"amount": "ten", "category": "Food", "notes": "Lunch"},  # Invalid amount
    {"amount": 20, "category": "Transport", "notes": "Taxi"},  # Valid amount
    {"amount": 15, "category": "Entertainment", "notes": "Movie"}  # Valid amount
]

def test_get_expenses_valid_date():
    response = client.get(f"/expenses/{test_date}")
    assert response.status_code == 200
    expenses = response.json()
    assert isinstance(expenses, list)
    for expense in expenses:
        assert 'amount' in expense
        assert 'category' in expense
        assert 'notes' in expense

def test_get_expenses_invalid_date():
    response = client.get(f"/expenses/{invalid_date}")
    assert response.status_code == 422  # Unprocessable Entity for invalid date format

def test_delete_expenses_valid_date():
    response = client.delete(f"/expenses/{test_date}")
    assert response.status_code == 200
    assert "message" in response.json()
    assert response.json()["message"] == "3 expense(s) deleted"  # Assuming 3 expenses were present for this date

def test_delete_expenses_no_data():
    response = client.delete(f"/expenses/2024-10-01")  # Assuming no data for this date
    assert response.status_code == 404
    assert response.json()["detail"] == "No expenses found for the specified date"

def test_delete_expenses_invalid_date():
    response = client.delete(f"/expenses/{invalid_date}")
    assert response.status_code == 422  # Unprocessable Entity for invalid date format

def test_add_or_update_expense_valid_data():
    response = client.post(f"/expenses/{test_date}", json=valid_expenses)
    assert response.status_code == 200
    assert "message" in response.json()
    assert response.json()["message"] == "Expenses added or updated successfully"
    # Verify the expenses were added
    get_response = client.get(f"/expenses/{test_date}")
    assert get_response.status_code == 200
    expenses = get_response.json()
    assert len(expenses) == len(valid_expenses)
    for i, expense in enumerate(expenses):
        assert expense["amount"] == valid_expenses[i]["amount"]
        assert expense["category"] == valid_expenses[i]["category"]
        assert expense["notes"] == valid_expenses[i]["notes"]

def test_add_or_update_expense_invalid_data():
    response = client.post(f"/expenses/{test_date}", json=invalid_expenses)
    assert response.status_code == 422  # Unprocessable Entity for invalid data format

def test_get_expense_summary_valid_date_range():
    start_date = "2024-09-01"
    end_date = "2024-09-30"
    response = client.post("/analytics/", json={"start_date": start_date, "end_date": end_date})
    assert response.status_code == 200
    summary = response.json()
    assert isinstance(summary, dict)
    assert "Food" in summary
    assert "Transport" in summary
    assert "Entertainment" in summary
    assert "total" in summary["Food"]
    assert "percentage" in summary["Food"]
    assert summary["Food"]["total"] == 835.5
    assert summary["Food"]["percentage"] > 0
    assert summary["Transport"]["total"] == 20
    assert summary["Transport"]["percentage"] > 0
    assert summary["Entertainment"]["total"] == 240.0
    assert summary["Entertainment"]["percentage"] > 0
    total_percentage = sum(item["percentage"] for item in summary.values())
    assert abs(total_percentage - 100) < 0.01  # Allow small floating point error

def test_get_expense_summary_invalid_date_range():
    response = client.post("/analytics/", json={"start_date": "2024-09-31", "end_date": "2024-09-30"})  # Invalid start date
    assert response.status_code == 422  # Unprocessable Entity for invalid date format  
    response = client.post("/analytics/", json={"start_date": "2024-09-01", "end_date": "2024-09-31"})  # Invalid end date
    assert response.status_code == 422  # Unprocessable Entity for invalid date format
    response = client.post("/analytics/", json={"start_date": "2024-09-31", "end_date": "2024-09-31"})  # Both dates invalid
    assert response.status_code == 422  # Unprocessable Entity for invalid date format

def test_get_expense_summary_no_data():
    response = client.post("/analytics/", json={"start_date": "2024-10-01", "end_date": "2024-10-05"})  # Assuming no data for this range
    assert response.status_code == 200
    summary = response.json()
    assert summary == {}

# To run the tests, use the command:
# pytest -s -v
# in the terminal from the project root directory.
# The -s flag allows print statements to be shown in the output.
# The -v flag enables verbose output.