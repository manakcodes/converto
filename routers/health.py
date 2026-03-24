from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
import sys
import platform

HEALTH_ROUTER = APIRouter(prefix="/health", tags=["HEALTH"])


@HEALTH_ROUTER.get("/", status_code=status.HTTP_200_OK)
async def health_status():
    return JSONResponse(
        status_code=200,
        content={
            "status": "OK",
            "state": "HEALTHY",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "system": {
                "python": sys.version.split(" ")[0],
                "platform": platform.system(),
                "machine": platform.machine(),
                "os": platform.platform(),
            },
            "app": {
                "name": "converto",
                "version": "1.0.0",
                "tagline": "16 unit categories. One consistent API.",
                "author": "manak",
                "github": "https://github.com/manakcodes/converto",
                "description": "Fast, minimal and lightweight unit converter API built using FastAPI",
            },
            "api": {
                "total_categories": 16,
                "total_endpoints": 15,
                "response_format": "consistent JSON across all endpoints",
                "docs": "/docs",
            },
        },
    )


@HEALTH_ROUTER.get("/ping", status_code=status.HTTP_200_OK)
async def ping():
    return JSONResponse(
        status_code=200,
        content={
            "ping": "pong",
            "status": "OK",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    )
