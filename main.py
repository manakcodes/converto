from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
from routers import (
    health,
    test,
    length,
    weight,
    angle,
    area,
    digital_storage,
    energy,
    force,
    frequency,
    luminance,
    power,
    pressure,
    speed,
    temperature,
    time,
    volume,
)


app = FastAPI(
    title="converto",
    description="Fast, minimal and lightweight unit converter API built using FastAPI",
    version="1.0.0",
)

ALL_ROUTERS = [
    health.HEALTH_ROUTER,
    test.TEST_ROUTER,
    length.LENGTH_ROUTER,
    weight.WEIGHT_ROUTER,
    angle.ANGLE_ROUTER,
    area.AREA_ROUTER,
    digital_storage.DIGITAL_STORAGE_ROUTER,
    energy.ENERGY_ROUTER,
    force.FORCE_ROUTER,
    frequency.FREQUENCY_ROUTER,
    temperature.TEMPERATURE_ROUTER,
    power.POWER_ROUTER,
    pressure.PRESSURE_ROUTER,
    speed.SPEED_ROUTER,
    luminance.LUMINANCE_ROUTER,
    time.TIME_ROUTER,
    volume.VOLUME_ROUTER,
]


for router in ALL_ROUTERS:
    app.include_router(router=router)


@app.get("/", status_code=status.HTTP_200_OK)
async def index():
    return JSONResponse(
        status_code=200,
        content={
            "api": "converto",
            "tagline": "16 unit categories. One consistent API.",
            "version": "1.0.0",
            "author": "manak",
            "github": "https://github.com/manakcodes/converto",
            "status": "RUNNING",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "about": "Converto is a fast, minimal and lightweight unit converter API built using FastAPI. Supports 16 unit categories with a consistent, predictable JSON response structure across all endpoints.",
            "categories": [
                {"name": "Length", "prefix": "/length", "example": "kilometer to mile"},
                {"name": "Weight", "prefix": "/weight", "example": "kilogram to pound"},
                {
                    "name": "Temperature",
                    "prefix": "/temperature",
                    "example": "celsius to fahrenheit",
                },
                {"name": "Area", "prefix": "/area", "example": "square_meter to acre"},
                {
                    "name": "Volume",
                    "prefix": "/volume",
                    "example": "liter to us_gallon",
                },
                {
                    "name": "Speed",
                    "prefix": "/speed",
                    "example": "kilometer_per_hour to knot",
                },
                {"name": "Time", "prefix": "/time", "example": "hour to second"},
                {
                    "name": "Digital Storage",
                    "prefix": "/digital_storage",
                    "example": "gigabyte to megabyte",
                },
                {
                    "name": "Energy",
                    "prefix": "/energy",
                    "example": "joule to kilocalorie",
                },
                {
                    "name": "Power",
                    "prefix": "/power",
                    "example": "watt to horsepower_mechanical",
                },
                {"name": "Pressure", "prefix": "/pressure", "example": "pascal to psi"},
                {
                    "name": "Frequency",
                    "prefix": "/frequency",
                    "example": "hertz to megahertz",
                },
                {
                    "name": "Force",
                    "prefix": "/force",
                    "example": "newton to pound_force",
                },
                {"name": "Angle", "prefix": "/angle", "example": "degree to radian"},
                {
                    "name": "Luminance",
                    "prefix": "/luminance",
                    "example": "candela_per_m2 to foot_lambert",
                },
                {
                    "name": "Fuel Economy",
                    "prefix": "/fuel_economy",
                    "example": "km_per_liter to mpg_us",
                },
            ],
            "stats": {
                "total_categories": 16,
                "total_endpoints": 15,
            },
            "quick_links": {
                "health": "/health/status",
                "ping": "/health/ping",
                "test": "/health/test",
                "docs": "/docs",
                "redoc": "/redoc",
            },
        },
    )


def main():
    print("Hello from converto!")
