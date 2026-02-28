from fastapi import FastAPI
from converto.routers import (
    health,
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
import uvicorn


app = FastAPI(
    title="converto",
    description="unit converter API",
    version="1.0.0",
    contact=None,
)


@app.get("/")
def root():
    return {
        "name": "converto",
        "version": "1.0.0",
        "description": "Unit Converter API",
        "docs": "/docs",
        "redocs": "/redoc",
        "health": "/health",
        "author": "manak",
    }


app.include_router(health.HEALTH_ROUTER)
app.include_router(length.LENGTH_ROUTER)
app.include_router(weight.WEIGHT_ROUTER)
app.include_router(angle.ANGLE_ROUTER)
app.include_router(area.AREA_ROUTER)
app.include_router(digital_storage.DIGITAL_STORAGE_ROUTER)
app.include_router(energy.ENERGY_ROUTER)
app.include_router(force.FORCE_ROUTER)
app.include_router(frequency.FREQUENCY_ROUTER)
app.include_router(temperature.TEMPERATURE_ROUTER)
app.include_router(power.POWER_ROUTER)
app.include_router(pressure.PRESSURE_ROUTER)
app.include_router(speed.SPEED_ROUTER)
app.include_router(luminance.LUMINANCE_ROUTER)
app.include_router(time.TIME_ROUTER)
app.include_router(volume.VOLUME_ROUTER)


def main():
    print("Hello from converto!")


if __name__ == "__main__":
    main()
    uvicorn.run(app="converto.main:app", host="127.0.0.1", port=8000, reload=True)
