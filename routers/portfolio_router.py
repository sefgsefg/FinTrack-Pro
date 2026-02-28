from fastapi import APIRouter, HTTPException, Depends, Query, status
from typing import List, Optional
from core.database import get_collection
from schemas.portfolio import PortfolioCreate, PortfolioResponse
from routers.auth_router import get_current_user
from bson import ObjectId
from datetime import datetime

router = APIRouter(prefix="/portfolio", tags=["Portfolio (Private)"])

@router.post("/", response_model=PortfolioResponse, status_code=status.HTTP_201_CREATED)
async def create_portfolio_record(
    portfolio_in: PortfolioCreate,
    current_user: dict = Depends(get_current_user)
):
    # Verify stock code exists
    market_collection = get_collection("financial_statements")
    stock = await market_collection.find_one({"stock_code": portfolio_in.stock_code})
    if not stock:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock code {portfolio_in.stock_code} not found in public data"
        )
        
    portfolio_collection = get_collection("portfolios")
    
    # Force bind owner_email to current user's email
    portfolio_dict = portfolio_in.model_dump()
    portfolio_dict["owner_email"] = current_user["email"]
    
    # Store in DB
    result = await portfolio_collection.insert_one(portfolio_dict)
    
    # Prepare response
    portfolio_dict["_id"] = str(result.inserted_id)
    return PortfolioResponse(**portfolio_dict)

@router.get("/", response_model=List[PortfolioResponse])
async def get_portfolios(
    skip: int = Query(0, ge=0, description="Pagination skip"),
    limit: int = Query(10, ge=1, le=100, description="Pagination limit"),
    current_user: dict = Depends(get_current_user)
):
    portfolio_collection = get_collection("portfolios")
    
    # Multi-tenant isolation: only fetch current user's portfolios
    cursor = portfolio_collection.find({"owner_email": current_user["email"]})
    cursor.skip(skip).limit(limit)
    
    results = await cursor.to_list(length=limit)
    
    # Convert ObjectIds to strings for Pydantic
    for r in results:
        r["_id"] = str(r["_id"])
        
    return results

@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_portfolio_record(
    record_id: str,
    current_user: dict = Depends(get_current_user)
):
    portfolio_collection = get_collection("portfolios")
    
    try:
        obj_id = ObjectId(record_id)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid record ID format"
        )
        
    # Security: must match both _id AND owner_email
    result = await portfolio_collection.delete_one({
        "_id": obj_id,
        "owner_email": current_user["email"]
    })
    
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or you don't have permission to delete it"
        )
    
    return {"message": "Deleted successfully"}
