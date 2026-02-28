from fastapi import APIRouter, HTTPException, Query, status
from core.database import get_collection
from schemas.market import FinancialStatementResponse
from typing import List, Optional

router = APIRouter(prefix="/market", tags=["Market Data (Public)"])

@router.get("/companies/{stock_code}", response_model=FinancialStatementResponse)
async def get_company_financials(stock_code: str):
    collection = get_collection("financial_statements")
    company = await collection.find_one({"stock_code": stock_code})
    
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with stock code {stock_code} not found"
        )
    return company

@router.get("/screener", response_model=List[FinancialStatementResponse])
async def stock_screener(
    min_eps: Optional[float] = Query(None, description="Minimum Earnings Per Share"),
    min_gross_margin: Optional[float] = Query(None, description="Minimum Gross Margin (%)")
):
    collection = get_collection("financial_statements")
    
    query = {}
    if min_eps is not None:
        query["eps"] = {"$gte": min_eps}
    if min_gross_margin is not None:
        if "gross_margin" not in query:
            query["gross_margin"] = {"$gte": min_gross_margin}
        else:
            # Should not happen with current logic, but safe pattern
            pass
            
    cursor = collection.find(query)
    results = await cursor.to_list(length=100)
    
    return results
