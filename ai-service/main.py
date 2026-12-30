from app.api.eligibility import router as eligibility_router
from fastapi import FastAPI
from app.api.schemes import router as scheme_router

app = FastAPI(
    title="Sahayak AI",
    description="Multilingual Government Welfare Assistance Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Sahayak AI!",
        "project": "Sahayak AI",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Service"
    }


app.include_router(scheme_router)
app.include_router(eligibility_router)
