from fastapi import APIRouter, status
from datetime import datetime, timezone


HEALTH_ROUTER = APIRouter(prefix="/health", tags=["HEALTH"])


@HEALTH_ROUTER.get("/", status_code=status.HTTP_200_OK)
async def health_check():
    return {
        "status": "ok",
        "state": "HEALTHY",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": "1.0.0",
    }
