# Expense-Tracking-System

A Web application to track daily expenses and be able to view useful analytics data based on the expenses done.

## Project Structure

- `backend/`: Contains the backend code for the application.
  - `server.py`: The main server file that sets up the FastAPI application and defines the API endpoints.
  - `db_helper.py`: Contains helper functions for interacting with the database.
  - `logging_setup.py`: Sets up the logging configuration for the application.
- `frontend/`: Contains the frontend code for the application.
  - `add_update.py`: Contains the code for the add/update expense form.
  - `analytics_by_category.py`: Contains the code for the analytics by category page.
  - `analytics_by_months.py`: Contains the code for the analytics by months page.
- `tests/`: Contains the unit tests for the application.
  - `backend/`: Contains the unit tests for the backend code.
  - `frontend/`: Contains the unit tests for the frontend code.
- `requirements.txt`: Contains the list of dependencies required for the application.
- `README.md`: This file.

## How to Run the Application

1. Install the dependencies by running `pip install -r requirements.txt`.
2. Start the application by running `uvicorn server:app --reload`.
3. Open your web browser and navigate to `http://localhost:8000` to access the application.

## API Endpoints

- `GET /expenses/{date}`: Returns the expenses for a specific date.
- `POST /expenses/{date}`: Adds or updates expenses for a specific date.
- `DELETE /expenses/{date}`: Deletes all expenses for a specific date.
- `GET /monthly_summary/`: Returns the monthly expense summary.
- `POST /analytics/`: Returns the expense summary by category for a specified date range.

## Testing

To run the tests, use the command `pytest` in the terminal from the project root directory.