from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.database import connect_to_mongo, close_mongo_connection
from routers.auth_router import router as auth_router
from routers.market_router import router as market_router
from routers.portfolio_router import router as portfolio_router
from routers.analytics_router import router as analytics_router

app = FastAPI(
    title="FinTrack Pro API",
    description="台灣股市財報與資產管理 API",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(market_router)
app.include_router(portfolio_router)
app.include_router(analytics_router)

@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()




@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()

@app.get("/")
async def root():
    return {"message": "Welcome to FinTrack Pro API"}


