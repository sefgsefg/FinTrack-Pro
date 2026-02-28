from pydantic import BaseModel, Field
from typing import Optional

class FinancialStatementBase(BaseModel):
    stock_code: str = Field(..., description="Stock code, e.g., 2330")
    company_name: str
    eps: float = Field(..., description="Earnings Per Share")
    gross_margin: float = Field(..., description="Gross Margin in %")
    current_ratio: float = Field(..., description="Current Ratio in %")
    report_date: str = Field(..., description="Report Date, e.g., 2023-Q3")

class FinancialStatementCreate(FinancialStatementBase):
    pass

class FinancialStatementResponse(FinancialStatementBase):
    id: str = Field(alias="_id")

class ScreenerParams(BaseModel):
    min_eps: Optional[float] = None
    min_gross_margin: Optional[float] = None
