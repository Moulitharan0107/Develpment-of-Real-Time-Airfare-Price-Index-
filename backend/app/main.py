from fastapi import FastAPI

app = FastAPI(
    title="India Airfare Price Index",
    description="API for permitted airfare observations and index analysis",
    version="0.1.0",
)

@app.get("/", tags=["General"])
def home():
    return {
        "message": "India Airfare Price Index API is running!",
        "status": "success",
    }

@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "project": "India Airfare Price Index",
    }
