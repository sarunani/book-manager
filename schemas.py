
from pydantic import BaseModel, Field, ConfigDict


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=150)
    description: str | None = None
    price: float = Field(ge=0)
    published_year: int | None = Field(
        default=None,
        ge=1000,
        le=2100
    )


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    price: float | None = Field(default=None, ge=0)
    published_year: int | None = Field(
        default=None,
        ge=1000,
        le=2100
    )


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    description: str | None
    price: float
    published_year: int | None

    model_config = ConfigDict(from_attributes=True)
