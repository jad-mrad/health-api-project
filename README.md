# Health Monitoring API

This project is a backend API built using FastAPI that processes heart rate data and returns health status.

## Features
- Accepts heart rate input
- Classifies status (Low, Normal, High, Very High, Extreme)
- Input validation (no negative values)
- Structured JSON responses

## Technologies
- Python
- FastAPI
- Pydantic

## How to run

1. Install dependencies:
pip install fastapi uvicorn

2. Run the server:
uvicorn main:app --reload

3. Open:
http://127.0.0.1:8000/docs

## Example Request
{
  "heart_rate": 105
}

## Example Response
{
  "status": "High",
  "alert": true,
  "message": "Heart rate is above normal"
}
