from fastapi import APIRouter, Depends, HTTPException, status
from core.database import get_collection
from schemas.portfolio import PortfolioSummaryResponse
from routers.auth_router import get_current_user
from typing import List

router = APIRouter(prefix="/analytics", tags=["Analytics (Private)"])

@router.get("/portfolio-summary", response_model=PortfolioSummaryResponse)
async def get_portfolio_summary(current_user: dict = Depends(get_current_user)):
    portfolio_collection = get_collection("portfolios")
    
    pipeline = [
        # Step 1: Match only the current user's portfolios
        {
            "$match": {
                "owner_email": current_user["email"]
            }
        },
        # Step 2: Lookup financial data based on stock_code
        {
            "$lookup": {
                "from": "financial_statements",
                "localField": "stock_code",
                "foreignField": "stock_code",
                "as": "financial_data"
            }
        },
        # Ensure we only process records where financial data was found
        {
            "$unwind": "$financial_data"
        },
        # Step 3: Project necessary fields and calculate individual investment cost
        {
            "$project": {
                "investment_cost": { "$multiply": ["$buy_price", "$quantity"] },
                "eps": "$financial_data.eps"
            }
        },
        # Step 4: Group all records to calculate total cost and average EPS
        {
            "$group": {
                "_id": None,
                "total_investment_cost": { "$sum": "$investment_cost" },
                "average_eps": { "$avg": "$eps" }
            }
        }
    ]
    
    cursor = portfolio_collection.aggregate(pipeline)
    results = await cursor.to_list(length=1)
    
    if not results:
        # User has no portfolio or no matches
        return {
            "total_investment_cost": 0.0,
            "average_eps": 0.0
        }
        
    summary = results[0]
    return {
        "total_investment_cost": round(summary.get("total_investment_cost", 0), 2),
        "average_eps": round(summary.get("average_eps", 0), 2)
    }
