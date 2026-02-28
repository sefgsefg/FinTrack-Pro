from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class PortfolioBase(BaseModel):
    stock_code: str = Field(..., description="Stock code, relates to financial_statements")
    buy_price: float = Field(..., gt=0, description="Buy price must be > 0")
    quantity: int = Field(..., gt=0, description="Quantity must be > 0")
    buy_date: datetime

class PortfolioCreate(PortfolioBase):
    pass
    # owner_email will be injected from JWT token in the router

class PortfolioResponse(PortfolioBase):
    id: str = Field(alias="_id")
    owner_email: EmailStr

class PortfolioSummaryResponse(BaseModel):
    total_investment_cost: float
    average_eps: float
