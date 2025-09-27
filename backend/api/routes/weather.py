from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from datetime import datetime, timedelta
import httpx
import asyncio

from core.config import settings
from models.weather import WeatherData, WeatherForecast
from services.weather_service import WeatherService
from services.ai_service import AIService

router = APIRouter()

# Initialize services
weather_service = WeatherService()
ai_service = AIService()

@router.get("/current/{location}")
async def get_current_weather(
    location: str,
    units: str = Query("metric", description="Temperature units (metric, imperial)")
):
    """
    Get current weather data for a location
    """
    try:
        weather_data = await weather_service.get_current_weather(location, units)
        return weather_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching weather data: {str(e)}")

@router.get("/forecast/{location}")
async def get_weather_forecast(
    location: str,
    days: int = Query(7, ge=1, le=14, description="Number of forecast days"),
    units: str = Query("metric", description="Temperature units")
):
    """
    Get weather forecast for a location
    """
    try:
        forecast_data = await weather_service.get_weather_forecast(location, days, units)
        return forecast_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching forecast: {str(e)}")

@router.get("/farming-advice/{location}")
async def get_farming_advice(
    location: str,
    crop_type: Optional[str] = Query(None, description="Specific crop type for advice")
):
    """
    Get AI-powered farming advice based on weather conditions
    """
    try:
        # Get current weather
        weather_data = await weather_service.get_current_weather(location)
        
        # Generate farming advice
        advice = await ai_service.generate_farming_advice(weather_data, crop_type)
        
        return {
            "location": location,
            "crop_type": crop_type,
            "weather_conditions": weather_data,
            "advice": advice,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating advice: {str(e)}")

@router.get("/alerts/{location}")
async def get_weather_alerts(
    location: str,
    severity: str = Query("all", description="Alert severity filter")
):
    """
    Get weather alerts and warnings for farming
    """
    try:
        alerts = await weather_service.get_weather_alerts(location, severity)
        return alerts
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching alerts: {str(e)}")

@router.get("/historical/{location}")
async def get_historical_weather(
    location: str,
    start_date: str = Query(..., description="Start date (YYYY-MM-DD)"),
    end_date: str = Query(..., description="End date (YYYY-MM-DD)"),
    metric: str = Query("temperature", description="Weather metric to analyze")
):
    """
    Get historical weather data for analysis
    """
    try:
        start = datetime.fromisoformat(start_date)
        end = datetime.fromisoformat(end_date)
        
        historical_data = await weather_service.get_historical_weather(
            location, start, end, metric
        )
        return historical_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching historical data: {str(e)}")

@router.post("/predict-yield")
async def predict_crop_yield(
    location: str,
    crop_type: str,
    planting_date: str,
    area: float,
    weather_data: Optional[dict] = None
):
    """
    Predict crop yield based on weather and farming conditions
    """
    try:
        planting_dt = datetime.fromisoformat(planting_date)
        
        # Use provided weather data or fetch current
        if not weather_data:
            weather_data = await weather_service.get_current_weather(location)
        
        # AI prediction
        prediction = await ai_service.predict_crop_yield(
            location, crop_type, planting_dt, area, weather_data
        )
        
        return {
            "location": location,
            "crop_type": crop_type,
            "planting_date": planting_date,
            "area_hectares": area,
            "predicted_yield": prediction,
            "confidence": prediction.get("confidence", 0.0),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error predicting yield: {str(e)}")

@router.get("/offline-sync")
async def get_offline_weather_data(
    location: str,
    last_sync: Optional[str] = Query(None, description="Last sync timestamp")
):
    """
    Get weather data optimized for offline sync
    """
    try:
        sync_data = await weather_service.get_offline_sync_data(location, last_sync)
        return sync_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error syncing data: {str(e)}")

