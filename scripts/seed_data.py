import asyncio
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.database import db, connect_to_mongo, close_mongo_connection, get_collection
from schemas.market import FinancialStatementCreate

FAKE_DATA = [
    {
        "stock_code": "2330",
        "company_name": "台積電",
        "eps": 32.34,
        "gross_margin": 53.0,
        "current_ratio": 240.5,
        "report_date": "2023-Q3"
    },
    {
        "stock_code": "2317",
        "company_name": "鴻海",
        "eps": 10.25,
        "gross_margin": 6.0,
        "current_ratio": 135.2,
        "report_date": "2023-Q3"
    },
    {
        "stock_code": "2454",
        "company_name": "聯發科",
        "eps": 48.51,
        "gross_margin": 47.3,
        "current_ratio": 180.0,
        "report_date": "2023-Q3"
    },
    {
        "stock_code": "2308",
        "company_name": "台達電",
        "eps": 12.86,
        "gross_margin": 29.5,
        "current_ratio": 165.4,
        "report_date": "2023-Q3"
    },
    {
        "stock_code": "2382",
        "company_name": "廣達",
        "eps": 10.31,
        "gross_margin": 7.8,
        "current_ratio": 120.3,
        "report_date": "2023-Q3"
    }
]

async def seed_data():
    await connect_to_mongo()
    collection = get_collection("financial_statements")
    
    # Check if data already exists
    count = await collection.count_documents({})
    if count > 0:
        print(f"Data already exists. Dropping collection 'financial_statements'...")
        await collection.drop()
    
    print("Inserting fake financial data...")
    for data in FAKE_DATA:
        # Validate data
        stmt = FinancialStatementCreate(**data)
        await collection.insert_one(stmt.model_dump())
        
    print(f"Inserted {len(FAKE_DATA)} records successfully.")
    
    # Create index on stock_code
    await collection.create_index("stock_code", unique=True)
    print("Created unique index on 'stock_code'")
    
    await close_mongo_connection()

if __name__ == "__main__":
    asyncio.run(seed_data())
