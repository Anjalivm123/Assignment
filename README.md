# CSV Data Viewer & Statistics Application
Assignment

This application is a lightweight full-stack solution that allows users to upload CSV files, view the data in a tabular format, and perform statistical analysis on individual columns. The backend is implemented using FastAPI, and the frontend uses simple HTML and JavaScript.

---

## Featurescd

- Upload CSV files
- Display CSV data in a table
- Column-wise statistics:
  - Minimum
  - Maximum
  - Mean
  - Median
  - Mode
  - Missing values count
- Histogram data for numeric columns
- Swagger UI for API testing
- Frontend connected using Fetch API

---

## Tech Stack

### Backend
- Python
- FastAPI
- Uvicorn
- pandas
- numpy

### Frontend
- HTML
- JavaScript (Vanilla)

---

## Project Structure

Assignment/

backend/
- main.py
- requirements.txt

frontend/
- dash.html

README.md

---

## Setup Instructions

### Backend Setup

Open a terminal and run:

cd backend  
pip install -r requirements.txt  
uvicorn main:app --reload

Backend will run at:  
http://127.0.0.1:8000

Swagger UI:  
http://127.0.0.1:8000/docs

---

### Frontend Setup

1. Open the frontend folder
2. Double-click dash.html
3. It will open in your browser

---

## API Endpoints

POST /api/upload  
Upload a CSV file

GET /api/dataset/{dataset_id}/table  
View dataset as table

GET /api/dataset/{dataset_id}/column/{column}/stats  
Get column statistics

GET /api/dataset/{dataset_id}/column/{column}/hist  
Get histogram data for numeric columns

---

## How to Use

1. Start the backend server
2. Open dash.html in browser
3. Upload a CSV file
4. View the table
5. Select a column and view statistics

---

## Notes

- Data is stored in memory (no database)
- Missing values are handled safely
- Histogram is available only for numeric columns

---

## Submission

This project is submitted as part of the Dromolys Full-Stack Technical Assignment.