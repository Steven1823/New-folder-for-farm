from fastapi import APIRouter, HTTPException, Request, Form
from typing import Dict, Any
import json
from datetime import datetime

from services.ussd_service import USSDService
from services.weather_service import WeatherService
from services.market_service import MarketService
from services.voice_service import VoiceService

router = APIRouter()

# Initialize services
ussd_service = USSDService()
weather_service = WeatherService()
market_service = MarketService()
voice_service = VoiceService()

@router.post("/callback")
async def ussd_callback(
    request: Request,
    sessionId: str = Form(...),
    phoneNumber: str = Form(...),
    text: str = Form(""),
    serviceCode: str = Form("*123#")
):
    """
    Handle USSD callback from Africa's Talking
    """
    try:
        # Parse the USSD text
        text_parts = text.split("*") if text else []
        current_level = len(text_parts)
        
        # Get user session
        session = await ussd_service.get_session(sessionId)
        
        # Process USSD request
        response = await process_ussd_request(
            sessionId, phoneNumber, text, current_level, session
        )
        
        return {
            "sessionId": sessionId,
            "message": response["message"],
            "action": response["action"]
        }
        
    except Exception as e:
        return {
            "sessionId": sessionId,
            "message": f"Error: {str(e)}",
            "action": "end"
        }

async def process_ussd_request(
    session_id: str, 
    phone_number: str, 
    text: str, 
    level: int, 
    session: Dict[str, Any]
) -> Dict[str, str]:
    """
    Process USSD request based on menu level
    """
    
    if level == 0:
        # Main menu
        return {
            "message": "Welcome to MavunoAI!\n\n1. Weather Info\n2. Market Prices\n3. Farming Tips\n4. My Crops\n5. Help\n0. Exit",
            "action": "request"
        }
    
    elif level == 1:
        # First level selection
        choice = text.split("*")[-1]
        
        if choice == "1":
            await ussd_service.update_session(session_id, {"menu": "weather", "level": 1})
            return {
                "message": "Weather Information\n\n1. Current Weather\n2. 3-Day Forecast\n3. Farming Advice\n0. Back",
                "action": "request"
            }
        elif choice == "2":
            await ussd_service.update_session(session_id, {"menu": "market", "level": 1})
            return {
                "message": "Market Prices\n\n1. Maize Prices\n2. Rice Prices\n3. Beans Prices\n4. All Crops\n0. Back",
                "action": "request"
            }
        elif choice == "3":
            await ussd_service.update_session(session_id, {"menu": "tips", "level": 1})
            return {
                "message": "Farming Tips\n\n1. Planting Tips\n2. Pest Control\n3. Harvest Tips\n4. Weather Tips\n0. Back",
                "action": "request"
            }
        elif choice == "4":
            await ussd_service.update_session(session_id, {"menu": "crops", "level": 1})
            return {
                "message": "My Crops\n\n1. Add New Crop\n2. View Crops\n3. Crop Status\n0. Back",
                "action": "request"
            }
        elif choice == "5":
            return {
                "message": "Help\n\nMavunoAI helps farmers with:\n- Weather forecasts\n- Market prices\n- Farming advice\n- Crop tracking\n\nFor support, call: +254700000000",
                "action": "end"
            }
        elif choice == "0":
            return {
                "message": "Thank you for using MavunoAI!",
                "action": "end"
            }
        else:
            return {
                "message": "Invalid choice. Please try again.\n\n1. Weather Info\n2. Market Prices\n3. Farming Tips\n4. My Crops\n5. Help\n0. Exit",
                "action": "request"
            }
    
    elif level == 2:
        # Second level selection
        choice = text.split("*")[-1]
        menu = session.get("menu", "")
        
        if menu == "weather":
            return await handle_weather_menu(session_id, choice)
        elif menu == "market":
            return await handle_market_menu(session_id, choice)
        elif menu == "tips":
            return await handle_tips_menu(session_id, choice)
        elif menu == "crops":
            return await handle_crops_menu(session_id, choice)
        else:
            return {
                "message": "Invalid session. Please start again.",
                "action": "end"
            }
    
    else:
        # Higher level selections
        return await handle_deeper_menu(session_id, text, level, session)

async def handle_weather_menu(session_id: str, choice: str) -> Dict[str, str]:
    """Handle weather menu selections"""
    
    if choice == "1":
        # Current weather
        weather_data = await weather_service.get_current_weather("Nairobi")  # Default location
        message = f"Current Weather:\n\nTemperature: {weather_data['temperature']}°C\nHumidity: {weather_data['humidity']}%\nRainfall: {weather_data['rainfall']}mm\nCondition: {weather_data['condition']}\n\nFarming Advice:\n{weather_data['advice']}"
        return {"message": message, "action": "end"}
    
    elif choice == "2":
        # 3-day forecast
        forecast = await weather_service.get_weather_forecast("Nairobi", 3)
        message = "3-Day Weather Forecast:\n\n"
        for day in forecast:
            message += f"{day['date']}: {day['temperature']}°C, {day['condition']}\n"
        message += "\nCheck app for detailed forecast."
        return {"message": message, "action": "end"}
    
    elif choice == "3":
        # Farming advice
        advice = await weather_service.get_farming_advice("Nairobi")
        return {"message": f"Farming Advice:\n\n{advice}", "action": "end"}
    
    elif choice == "0":
        return {
            "message": "Weather Information\n\n1. Current Weather\n2. 3-Day Forecast\n3. Farming Advice\n0. Back",
            "action": "request"
        }
    
    else:
        return {
            "message": "Invalid choice. Please try again.\n\n1. Current Weather\n2. 3-Day Forecast\n3. Farming Advice\n0. Back",
            "action": "request"
        }

async def handle_market_menu(session_id: str, choice: str) -> Dict[str, str]:
    """Handle market menu selections"""
    
    if choice in ["1", "2", "3", "4"]:
        crop_types = {
            "1": "Maize",
            "2": "Rice", 
            "3": "Beans",
            "4": "All"
        }
        
        crop_type = crop_types[choice]
        prices = await market_service.get_market_prices("Nairobi", crop_type if choice != "4" else None, 5)
        
        message = f"Market Prices - {crop_type}:\n\n"
        for price in prices:
            message += f"{price['crop_type']}: {price['price']}/{price['unit']}\n"
            message += f"Trend: {price['trend']}\n\n"
        
        message += "For detailed prices, use the MavunoAI app."
        return {"message": message, "action": "end"}
    
    elif choice == "0":
        return {
            "message": "Market Prices\n\n1. Maize Prices\n2. Rice Prices\n3. Beans Prices\n4. All Crops\n0. Back",
            "action": "request"
        }
    
    else:
        return {
            "message": "Invalid choice. Please try again.\n\n1. Maize Prices\n2. Rice Prices\n3. Beans Prices\n4. All Crops\n0. Back",
            "action": "request"
        }

async def handle_tips_menu(session_id: str, choice: str) -> Dict[str, str]:
    """Handle farming tips menu selections"""
    
    tips = {
        "1": "Planting Tips:\n\n- Plant at the right time\n- Use quality seeds\n- Prepare soil well\n- Water regularly\n- Space plants properly",
        "2": "Pest Control:\n\n- Monitor crops daily\n- Use natural pesticides\n- Rotate crops\n- Keep fields clean\n- Remove infected plants",
        "3": "Harvest Tips:\n\n- Harvest at right time\n- Use clean tools\n- Store properly\n- Check for quality\n- Handle with care",
        "4": "Weather Tips:\n\n- Check forecast daily\n- Water early morning\n- Protect from extreme weather\n- Use mulch for moisture\n- Plan activities accordingly"
    }
    
    if choice in tips:
        return {"message": tips[choice], "action": "end"}
    elif choice == "0":
        return {
            "message": "Farming Tips\n\n1. Planting Tips\n2. Pest Control\n3. Harvest Tips\n4. Weather Tips\n0. Back",
            "action": "request"
        }
    else:
        return {
            "message": "Invalid choice. Please try again.\n\n1. Planting Tips\n2. Pest Control\n3. Harvest Tips\n4. Weather Tips\n0. Back",
            "action": "request"
        }

async def handle_crops_menu(session_id: str, choice: str) -> Dict[str, str]:
    """Handle crops menu selections"""
    
    if choice == "1":
        return {
            "message": "To add crops, use the MavunoAI mobile app for better experience. You can track your crops, get personalized advice, and sync data offline.",
            "action": "end"
        }
    elif choice == "2":
        return {
            "message": "To view your crops, use the MavunoAI mobile app. You can see crop status, growth progress, and get AI-powered recommendations.",
            "action": "end"
        }
    elif choice == "3":
        return {
            "message": "Crop Status:\n\n- Check app for detailed status\n- Monitor growth regularly\n- Update progress weekly\n- Take photos for records\n- Get AI recommendations",
            "action": "end"
        }
    elif choice == "0":
        return {
            "message": "My Crops\n\n1. Add New Crop\n2. View Crops\n3. Crop Status\n0. Back",
            "action": "request"
        }
    else:
        return {
            "message": "Invalid choice. Please try again.\n\n1. Add New Crop\n2. View Crops\n3. Crop Status\n0. Back",
            "action": "request"
        }

async def handle_deeper_menu(session_id: str, text: str, level: int, session: Dict[str, Any]) -> Dict[str, str]:
    """Handle deeper menu levels"""
    return {
        "message": "For more detailed information, please use the MavunoAI mobile app. Download from your app store.",
        "action": "end"
    }

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Get USSD session information"""
    try:
        session = await ussd_service.get_session(session_id)
        return {"session": session}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting session: {str(e)}")

@router.delete("/session/{session_id}")
async def clear_session(session_id: str):
    """Clear USSD session"""
    try:
        await ussd_service.clear_session(session_id)
        return {"message": "Session cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing session: {str(e)}")

