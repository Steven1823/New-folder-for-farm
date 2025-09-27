from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime, timedelta

from services.market_service import MarketService
from services.ai_service import AIService
from models.market import MarketPrice, PriceForecast, Buyer

router = APIRouter()

# Initialize services
market_service = MarketService()
ai_service = AIService()

@router.get("/prices/{location}")
async def get_market_prices(
    location: str,
    crop_type: Optional[str] = Query(None, description="Filter by crop type"),
    limit: int = Query(20, ge=1, le=100, description="Number of results")
):
    """
    Get current market prices for crops
    """
    try:
        prices = await market_service.get_market_prices(location, crop_type, limit)
        return {
            "location": location,
            "prices": prices,
            "timestamp": datetime.utcnow().isoformat(),
            "count": len(prices)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching prices: {str(e)}")

@router.get("/forecast/{location}")
async def get_price_forecast(
    location: str,
    crop_type: str,
    days: int = Query(30, ge=7, le=90, description="Forecast period in days")
):
    """
    Get AI-powered price forecasts for crops
    """
    try:
        forecast = await ai_service.predict_price_trends(location, crop_type, days)
        return {
            "location": location,
            "crop_type": crop_type,
            "forecast_period_days": days,
            "forecast": forecast,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating forecast: {str(e)}")

@router.get("/buyers/{location}")
async def get_nearby_buyers(
    location: str,
    crop_type: Optional[str] = Query(None, description="Filter by crop type"),
    radius_km: float = Query(50.0, ge=1.0, le=200.0, description="Search radius in kilometers"),
    min_rating: float = Query(3.0, ge=0.0, le=5.0, description="Minimum buyer rating")
):
    """
    Find nearby buyers for crops
    """
    try:
        buyers = await market_service.get_nearby_buyers(
            location, crop_type, radius_km, min_rating
        )
        return {
            "location": location,
            "search_radius_km": radius_km,
            "buyers": buyers,
            "timestamp": datetime.utcnow().isoformat(),
            "count": len(buyers)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error finding buyers: {str(e)}")

@router.get("/trends/{location}")
async def get_market_trends(
    location: str,
    crop_type: Optional[str] = Query(None, description="Filter by crop type"),
    period_days: int = Query(30, ge=7, le=365, description="Analysis period")
):
    """
    Get market trend analysis
    """
    try:
        trends = await market_service.get_market_trends(location, crop_type, period_days)
        return {
            "location": location,
            "crop_type": crop_type,
            "period_days": period_days,
            "trends": trends,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing trends: {str(e)}")

@router.post("/sell-request")
async def create_sell_request(
    location: str,
    crop_type: str,
    quantity: float,
    quality: str,
    price_expectation: Optional[float] = None,
    contact_info: Optional[str] = None
):
    """
    Create a sell request for crops
    """
    try:
        sell_request = await market_service.create_sell_request(
            location, crop_type, quantity, quality, price_expectation, contact_info
        )
        return {
            "request_id": sell_request["id"],
            "status": "created",
            "message": "Sell request created successfully",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating sell request: {str(e)}")

@router.get("/recommendations/{location}")
async def get_market_recommendations(
    location: str,
    user_crops: List[str] = Query(..., description="List of user's crops")
):
    """
    Get personalized market recommendations
    """
    try:
        recommendations = await ai_service.get_market_recommendations(
            location, user_crops
        )
        return {
            "location": location,
            "user_crops": user_crops,
            "recommendations": recommendations,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendations: {str(e)}")

@router.get("/price-alerts")
async def get_price_alerts(
    location: str,
    crop_types: List[str] = Query(..., description="Crops to monitor"),
    threshold_percent: float = Query(10.0, ge=1.0, le=50.0, description="Price change threshold")
):
    """
    Get price alerts for significant changes
    """
    try:
        alerts = await market_service.get_price_alerts(
            location, crop_types, threshold_percent
        )
        return {
            "location": location,
            "crop_types": crop_types,
            "threshold_percent": threshold_percent,
            "alerts": alerts,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching alerts: {str(e)}")

@router.get("/offline-sync")
async def get_offline_market_data(
    location: str,
    last_sync: Optional[str] = Query(None, description="Last sync timestamp")
):
    """
    Get market data optimized for offline sync
    """
    try:
        sync_data = await market_service.get_offline_sync_data(location, last_sync)
        return sync_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error syncing data: {str(e)}")

