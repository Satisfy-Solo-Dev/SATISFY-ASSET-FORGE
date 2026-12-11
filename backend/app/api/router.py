
from fastapi import APIRouter

api_router = APIRouter()

@api_router.get("/status", tags=["System"])
async def system_status():
    return {
        "engine": "SATISFY ASSET FORGE",
        "api": "online",
        "text_to_3d": "not_connected",
        "image_to_3d": "not_connected",
        "export_engine": "not_connected",
    }
