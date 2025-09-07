from pydantic import BaseModel

# pydantic , use for data validation

class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
