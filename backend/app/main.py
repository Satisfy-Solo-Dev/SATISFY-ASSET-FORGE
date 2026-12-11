
from fastapi import FastAPI

app = FastAPI(
    title="SATISFY ASSET FORGE API",
    description="Backend API for AI-powered 3D asset generation.",
    version="0.1.0",
)

@app.get("/")
async def root():
    return {
        "name": "SATISFY ASSET FORGE",
        "service": "backend-api",
        "status": "online",
        "version": "0.1.0",
    }

@app.get("/health")
async def health():
    return {
        "ok": True,
        "service": "satisfy-backend",
    }
