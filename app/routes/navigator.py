import math
import requests
import os

from app.database import (
    campus_places_collection,
    navigation_history_collection
)
from app.routes.auth import verify_session
from app.schemas.schemas import CampusPlace

from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Depends
from dotenv import load_dotenv
from pymongo.errors import PyMongoError


load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

router = APIRouter(tags=["Campus Navigation"], prefix="/api", dependencies=[Depends(verify_session)])

@router.post("/campus/places", summary="Add a new campus place", description="Adds a new campus place to the database.")
def add_places(place:CampusPlace):
    try:
        campus_places_collection.insert_one(place.model_dump())

        return {
        "message": f"Campus place '{place.name}' has been added successfully."
        }

    except PyMongoError as exc:
        raise HTTPException(
        status_code=500,
        detail="Unable to add campus place."
        ) from exc


@router.get("/campus/places", summary="Retrieve all campus places", description="Retrieves all campus places from the database.")
def get_places():
    places = list(campus_places_collection.find({},{"_id":0}))
    return places


@router.get("/campus/places/{place_name}", summary="Retrieve a specific campus place", description="Retrieves a specific campus place from the database.")
def get_place(place_name: str):

    place = campus_places_collection.find_one(
        {"name": place_name},
        {"_id": 0}
    )

    if place:
        return {
            "message": f"Place record retrieved successfully for {place_name}",
            "data": place
        }

    return {
        "message": f"No Place found with name '{place_name}'"
    }    


@router.get("/campus/distance/{from_place}/{to_place}", summary="Calculate distance between two campus places")
def calculate_distance(from_place: str, to_place: str):

    source = campus_places_collection.find_one(
        {"name": from_place},
        {"_id": 0}
    )

    destination = campus_places_collection.find_one(
        {"name": to_place},
        {"_id": 0}
    )

    if not source:
        return {"message": f"{from_place} not found"}

    if not destination:
        return {"message": f"{to_place} not found"}

    lat1 = source["latitude"]
    lon1 = source["longitude"]

    lat2 = destination["latitude"]
    lon2 = destination["longitude"]

    distance = math.sqrt(
        (lat2 - lat1) ** 2 +
        (lon2 - lon1) ** 2
    )

    navigation_history_collection.insert_one({
    "type": "distance",
    "from": from_place,
    "to": to_place,
    "distance": round(distance, 4)
    })

    return {
        "from": from_place,
        "to": to_place,
        "distance": round(distance, 4)
    }

@router.get("/campus/history", summary="Retrieve navigation history")
def get_history():

    history = list(
        navigation_history_collection.find({},{"_id": 0})
    )
    return history


@router.get("/campus/weather/{place_name}", summary="Retrieve weather information for a specific place")
def get_weather(place_name: str):

    place = campus_places_collection.find_one(
        {"name": place_name},
        {"_id": 0}
    )

    if not place:
        return {"message": f"No Place found with name '{place_name}'"}

    latitude = place["latitude"]
    longitude = place["longitude"]

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"lat={latitude}"
        f"&lon={longitude}"
        f"&appid={OPENWEATHER_API_KEY}"
        f"&units=metric"
    )
    try:
        response = requests.get(url)
        response.raise_for_status()

        weather_data = response.json()

        navigation_history_collection.insert_one({
        "type": "weather",
        "place": place_name,
        "temperature": weather_data["main"]["temp"]
        })

        return {
        "place": place_name,
        "latitude": latitude,
        "longitude": longitude,
        "temperature": weather_data["main"]["temp"],
        "feels_like": weather_data["main"]["feels_like"],
        "humidity": weather_data["main"]["humidity"],
        "weather": weather_data["weather"][0]["description"],
        "wind_speed": weather_data["wind"]["speed"]
        }
    
    except requests.exceptions.ConnectionError:
        raise HTTPException(
        status_code=503,
        detail="Weather service is currently unavailable."
        )


    navigation_history_collection.insert_one({
        "type": "weather",
        "place": place_name,
        "temperature": weather_data["main"]["temp"]
    })
