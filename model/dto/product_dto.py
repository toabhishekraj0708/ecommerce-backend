from pydantic import BaseModel, Field


class ProductDTO(BaseModel):
    category: str
    sub_category: str | None = None
    type: str
    brand: str
    specification: str
    price: int = Field(ge=0)
