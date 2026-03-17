from pydantic import BaseModel
from typing import Optional


class ExpenseData(BaseModel):
    amount: float = 0.0
    currency: str = "INR"
    category: str = ""
    merchant: str = ""
    location: str = ""
    date: str = ""
    description: str = ""
    bill_link: Optional[str] = None


class TextRequest(BaseModel):
    text: str


class ImageRequest(BaseModel):
    image_url: str


class ProcessResponse(BaseModel):
    success: bool
    message: str
    data: Optional[ExpenseData] = None
