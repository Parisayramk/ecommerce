from pydantic import BaseModel, condecimal, constr, conint, validator
from typing import Optional


class ProductBase(BaseModel):
    name: constr(strip_whitespace=True, min_length=1, max_length=255)
    description: Optional[str] = None
    price: condecimal(gt=0, max_digits=10, decimal_places=2)
    quantity: conint(ge=0)

    model_config = {"from_attributes": True}


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[constr(strip_whitespace=True, min_length=1, max_length=255)] = None
    description: Optional[str] = None
    price: Optional[condecimal(gt=0, max_digits=10, decimal_places=2)] = None
    quantity: Optional[conint(ge=0)] = None

    model_config = {"from_attributes": True}


class ProductResponse(ProductBase):
    id: int
    created_at: Optional[str]

    model_config = {"from_attributes": True}
