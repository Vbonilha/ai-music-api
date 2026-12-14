from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    description: str = Field(
        ...,
        min_length=3,
        max_length=500,
        examples=["calm forest with distant rain, meditative"],
    )
    style: str = Field(
        "ambient",
        examples=["ambient", "cinematic", "lofi", "electronic", "acoustic", "jazz"],
    )

    model_config = {"json_schema_extra": {"example": {"description": "calm forest with distant rain", "style": "ambient"}}}


class StylesResponse(BaseModel):
    styles: list[str]
    descriptions: dict[str, str]


class ErrorResponse(BaseModel):
    detail: str
