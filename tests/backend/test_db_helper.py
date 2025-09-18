from backend import db_helper

def test_fetch_expenses_for_date():
    expenses = db_helper.fetch_expenses_for_date('2024-09-30')
    print(expenses)
    assert isinstance(expenses, list)
    assert len(expenses) == 3
    assert all(isinstance(expense, dict) for expense in expenses)
    assert all('expense_date' in expense and expense['expense_date'].strftime('%Y-%m-%d') == '2024-09-30' for expense in expenses)
    assert all('amount' in expense for expense in expenses)
    assert all('category' in expense for expense in expenses)
    assert all('notes' in expense for expense in expenses)

def test_fetch_expense_summary():
    summary = db_helper.fetch_expense_summary('2024-09-01', '2024-09-30')
    print(summary)
    assert isinstance(summary, list)
    assert len(summary) == 6
    assert all(isinstance(item, dict) for item in summary)
    assert all('category' in item for item in summary)
    assert all('total' in item and isinstance(item['total'], float) for item in summary)

# Invalid date format test
def test_invalid_date_format():
    try:
        db_helper.fetch_expenses_for_date('invalid_date')
        assert False, "Expected an exception for invalid date format"
    except Exception as e:
        print(f"Caught expected exception: {e}")
        assert True