from decimal import Decimal

from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict,  field_validator


class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    sku: str = Field(min_length=3, max_length=32)
    price: Decimal = Field(gt=0)
    is_active: bool = True

    model_config = ConfigDict(str_strip_whitespace=True)


    @field_validator("sku")
    @classmethod
    def validate_sku(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Invalid SKU")

        return value


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    sku: str | None = Field(default=None, min_length=3, max_length=32)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    is_active: bool | None = None

    model_config = ConfigDict(str_strip_whitespace=True)


    @field_validator("sku")
    @classmethod
    def validate_sku(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if isinstance(value, str):
            value = value.strip()
            if len(value) < 3:
                raise ValueError("Invalid SKU")

        return value


class ProductCreate(ProductBase):
    pass


class ProductResponse(BaseModel):
    id: UUID
    name: str
    description: str | None
    sku: str
    price: Decimal
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
