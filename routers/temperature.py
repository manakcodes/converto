from fastapi import APIRouter, Body
from ..schemas.response_schema import ValidateResponseClass
from ..utility.conversion import convert_to
from ..utility.utility import api_response


TEMPERATURE_ROUTER = APIRouter(prefix="/temperature", tags=["TEMPERATURE"])


@TEMPERATURE_ROUTER.post("/{temperature_value}")
async def temperature(
    temperature_value: float, temperature_from_unit: str, temperature_to_unit: str
):
    normalized_temperature_from_unit: str = temperature_from_unit.strip().casefold()
    normalized_temperature_to_unit: str = temperature_to_unit.strip().casefold()

    response = convert_temperature(
        temperature_value=temperature_value,
        temperature_from_unit=normalized_temperature_from_unit,
        temperature_to_unit=normalized_temperature_to_unit,
    )

    return api_response(
        data=[response["result"]],
        message=(
            f"SUCCESSFULLY CONVERTED {normalized_temperature_from_unit} to {normalized_temperature_to_unit}"
            if response["result"] is not None
            else response["message"]
        ),
        success=True if response["result"] is not None else False,
        error=None if response["result"] is not None else response["message"],
    )
