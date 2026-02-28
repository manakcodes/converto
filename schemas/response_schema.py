from pydantic import BaseModel, Field


class ValidateResponseClass(BaseModel):
    unit_value: float = Field(
        ...,
        gt=0,
        description="this is a *REQUIRED field* and it should be of type *FLOAT* and should be greater than 0",
    )
    unit_to_value: str = Field(
        ..., description="this is a *REQUIRED field* and it should be of type *STRING*"
    )
    unit_from_value: str = Field(
        ..., description="this is a *REQUIRED field* and it should be of type *STRING*"
    )
