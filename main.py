from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
import random

app = FastAPI(
    title="Financial Exchange API",
    version="1.0.0",
    description="API for retrieving financial market data including gold prices"
)

class GoldPrice(BaseModel):
    price_usd: float
    currency: str
    unit: str
    timestamp: str
    change_24h: float
    change_percent_24h: float

class HealthResponse(BaseModel):
    message: str
    status: str
    timestamp: str

# Simulated gold price data (in production, this would come from a real API)
def get_simulated_gold_price() -> dict:
    """Simulate gold price data"""
    base_price = 2050.00  # Base gold price per troy ounce
    variation = random.uniform(-20, 20)
    current_price = round(base_price + variation, 2)
    change_24h = round(random.uniform(-30, 30), 2)
    change_percent = round((change_24h / base_price) * 100, 2)
    
    return {
        "price_usd": current_price,
        "currency": "USD",
        "unit": "troy ounce",
        "timestamp": datetime.utcnow().isoformat(),
        "change_24h": change_24h,
        "change_percent_24h": change_percent
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Financial Exchange API",
        "version": "1.0.0",
        "endpoints": {
            "gold_price": "/api/gold/price",
            "gold_price_gram": "/api/gold/price/gram",
            "health": "/health",
            "docs": "/docs"
        }
    }

@app.get("/api/gold/price", response_model=GoldPrice)
async def get_gold_price():
    """Get current gold price per troy ounce in USD"""
    try:
        price_data = get_simulated_gold_price()
        return GoldPrice(**price_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching gold price: {str(e)}")

@app.get("/api/gold/price/gram")
async def get_gold_price_per_gram():
    """Get current gold price per gram in USD"""
    try:
        price_data = get_simulated_gold_price()
        # Convert troy ounce to gram (1 troy ounce = 31.1035 grams)
        price_per_gram = round(price_data["price_usd"] / 31.1035, 2)
        
        return {
            "price_usd": price_per_gram,
            "currency": "USD",
            "unit": "gram",
            "timestamp": price_data["timestamp"],
            "change_24h": round(price_data["change_24h"] / 31.1035, 2),
            "change_percent_24h": price_data["change_percent_24h"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching gold price: {str(e)}")

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        message="Financial Exchange API is running",
        status="healthy",
        timestamp=datetime.utcnow().isoformat()
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)