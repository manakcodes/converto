from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone

TEST_ROUTER = APIRouter(prefix="/test", tags=["TEST"])


@TEST_ROUTER.get("/test", status_code=status.HTTP_200_OK)
async def test():
    return JSONResponse(
        status_code=200,
        content={
            "description": "Reference for both response structures returned by Converto",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "success_response": {
                "description": "Returned when conversion is valid and successful",
                "structure": {
                    "success": "bool   — always True on success",
                    "message": "str    — human readable description of the conversion",
                    "data": "list   — always a list, contains the conversion result",
                    "error": "null   — always null on success",
                    "timestamp": "str    — ISO 8601 UTC timestamp",
                },
                "example": {
                    "success": True,
                    "message": "SUCCESSFULLY CONVERTED centimeter to kilometer",
                    "data": [0.02],
                    "error": None,
                    "timestamp": "2026-02-28T11:50:17.103862+00:00",
                },
            },
            "failure_response": {
                "description": "Returned when input is invalid or conversion fails",
                "possible_causes": [
                    "unknown unit name in the given category",
                    "value below absolute zero for temperature conversions",
                    "missing required query parameters",
                    "unsupported unit category",
                ],
                "structure": {
                    "success": "bool   — always False on failure",
                    "message": "str    — what went wrong and why",
                    "data": "list   — always [null] on failure",
                    "error": "str    — detailed error description",
                    "timestamp": "str    — ISO 8601 UTC timestamp",
                },
                "example": {
                    "success": False,
                    "message": "UNKNOWN UNIT 'centimeterssss' IN CATEGORY 'length'",
                    "data": [None],
                    "error": "UNKNOWN UNIT 'centimeterssss' IN CATEGORY 'length'",
                    "timestamp": "2026-02-28T11:50:42.576696+00:00",
                },
            },
            "how_to_convert": {
                "description": "Every conversion endpoint follows this exact pattern",
                "pattern": "GET /{category}?value={value}&from_unit={from}&to_unit={to}",
                "examples": [
                    "GET /length?value=100&from_unit=centimeter&to_unit=kilometer",
                    "GET /weight?value=70&from_unit=kilogram&to_unit=pound",
                    "GET /temperature?value=100&from_unit=celsius&to_unit=fahrenheit",
                    "GET /speed?value=60&from_unit=kilometer_per_hour&to_unit=mile_per_hour",
                ],
            },
            "notes": [
                "data is always a list — even for single conversion results",
                "error is always null on success",
                "data is always [null] on failure",
                "temperature conversions validate absolute zero per unit",
                "all timestamps are ISO 8601 UTC format",
                "success in body always mirrors the HTTP status code",
            ],
        },
    )
