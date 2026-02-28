from fastapi import APIRouter, Body
from converto.schemas.response_schema import ValidateResponseClass
from converto.utility.conversion import convert_to
from converto.utility.utility import api_response


DIGITAL_STORAGE_ROUTER = APIRouter(prefix="/digital-storage", tags=["DIGITAL-STORAGE"])


@DIGITAL_STORAGE_ROUTER.post("/")
async def convert_length(response: ValidateResponseClass = Body()):
    normalized_from_unit: str = response.unit_from_value.strip().casefold()
    normalized_to_unit: str = response.unit_to_value.strip().casefold()
    response = convert_to(
        "digital_storage", response.unit_value, normalized_from_unit, normalized_to_unit
    )

    return api_response(
        data=[response["result"]],
        message=(
            f"SUCCESSFULLY CONVERTED {normalized_from_unit} to {normalized_to_unit}"
            if response["result"] is not None
            else response["message"]
        ),
        success=True if response["result"] is not None else False,
        error=None if response["result"] is not None else response["message"],
    )
