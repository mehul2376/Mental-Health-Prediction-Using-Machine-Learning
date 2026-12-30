
import math
import joblib
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, field_validator
from fastapi.responses import JSONResponse
from typing import Literal
from fastapi.middleware.cors import CORSMiddleware

model = joblib.load('Mental_health_model.pk1')

top_countries = [
    'Other', 'India', 'USA', 'Canada', 'Australia',
    'UK', 'Germany', 'Mexico', 'Turkey', 'France'
]

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def handle_validation_error(request: Request, exc: RequestValidationError):
    errors = exc.errors()
    for error in errors:
        value = error.get('input')
        if isinstance(value, float) and not math.isfinite(value):
            error['input'] = str(value)
    return JSONResponse(
        status_code=422,
        content={'detail': jsonable_encoder(errors)}
    )


# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# A first Pydantic model

class StudentData(BaseModel):

    age: int = Field(..., ge=10, le=100)

    gender: Literal['Male', 'Female']

    country: str

    academic_level: Literal[
        'Undergraduate', 'Graduate', 'High School'
    ]

    most_used_platform: Literal[
        'Facebook', 'LinkedIn', 'Instagram', 'Snapchat',
        'Twitter', 'YouTube', 'TikTok', 'LINE', 'KakaoTalk',
        'VKontakte', 'WhatsApp', 'WeChat'
    ]

    purpose_of_use: Literal[
        'Networking', 'Education', 'Entertainment', 'News'
    ]

    avg_daily_usage_hourse: float = Field(..., ge=0, le=24)

    daily_unlocks: int = Field(..., ge=0)

    study_hours: float = Field(..., ge=0, le=24)

    physical_activity_hours: float = Field(..., ge=0, le=24)

    sleep_hours_per_night: float = Field(..., ge=0, le=24)

    stress_level: Literal[
        'Medium', 'Low', 'Very High', 'High'
    ]

    @field_validator(
        'avg_daily_usage_hourse',
        'study_hours',
        'physical_activity_hours',
        'sleep_hours_per_night',
        mode='before'
    )
    @classmethod
    def reject_non_finite_values(cls, value: object) -> object:
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError('Value must be finite.')
        return value


# Describe what we send back

class PredictionResponse(BaseModel):

    predict_mental_health_score: float


@app.get('/')
def greet():

    return {'Welcome to Sheryians Ai school'}


@app.post('/predict', response_model=PredictionResponse)
def predict(data: StudentData):

    country_group = (
        data.country if data.country in top_countries else "Other"
    )

    input_row = pd.DataFrame([{

        'Age': data.age,

        'Gender': data.gender,

        'Country': country_group,

        'Academic_Level': data.academic_level,

        'Most_Used_Platform': data.most_used_platform,

        'Purpose_Of_Use': data.purpose_of_use,

        'Avg_Daily_Usage_Hours': data.avg_daily_usage_hourse,

        'Daily_Unlocks': data.daily_unlocks,

        'Study_Hours': data.study_hours,

        'Physical_Activity_Hours': data.physical_activity_hours,

        'Sleep_Hours_Per_Night': data.sleep_hours_per_night,

        'Stress_Level': data.stress_level,

        'Grouped_Country': country_group

    }])

    prediction = model.predict(input_row)[0]

    return PredictionResponse(
        predict_mental_health_score=round(float(prediction), 2)
    )
