
from fastapi import FastAPI
from app.booking import router as booking_router



# Create our FastAPI application
app = FastAPI(
    title="VoiceGuard AI",
    description="Voice AI Quality Engineering Platform",
    version="1.0.0"
)
app.include_router(booking_router)
# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to VoiceGuard AI",
        "status": "Running",
        "project": "Voice AI Quality Engineering Platform"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
