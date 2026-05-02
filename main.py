from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class HeartRate(BaseModel):
    heart_rate: int = Field(..., ge=0, le=220)


@app.get("/")
def home():
    return {"message": "My first API is working"}


@app.post("/check")
def check_heart_rate(data: HeartRate):
    hr = data.heart_rate

    if hr > 140:
        return {
            "status": "Extreme",
            "alert": True,
            "message": "Heart rate is critically high"
        }

    elif hr > 110:
        return {
            "status": "Very High",
            "alert": True,
            "message": "Heart rate is very high"
        }

    elif hr > 100:
        return {
            "status": "High",
            "alert": True,
            "message": "Heart rate is above normal"
        }

    elif hr >= 60:
        return {
            "status": "Normal",
            "alert": False,
            "message": "Heart rate is normal"
        }

    else:
        return {
            "status": "Low",
            "alert": True,
            "message": "Heart rate is below normal"
        }