"""
AQI routes
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.aqi.schemas import AQILocationRequest, AQILocationResponse, AQITrendResponse, AQIReadingCreate
from app.aqi.service import AQIService
from app.utils.response import success_response

router = APIRouter()


@router.get("/location", response_model=dict)
async def get_aqi_by_location(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude"),
    db: Session = Depends(get_db)
):
    """Get AQI for a specific location"""
    data = await AQIService.get_aqi_by_location(db, lat, lon)
    return success_response(data=data)


@router.get("/trend", response_model=dict)
async def get_aqi_trend(
    days: int = Query(7, ge=1, le=30, description="Number of days"),
    db: Session = Depends(get_db)
):
    """Get AQI trend for the last N days"""
    data = AQIService.get_aqi_trend(db, days)
    return success_response(data=data)


@router.get("/stations", response_model=dict)
async def get_stations(
    db: Session = Depends(get_db)
):
    """Get all active AQI stations"""
    from app.aqi.models import AQIStation
    stations = db.query(AQIStation).filter(AQIStation.is_active == True).all()
    return success_response(
        data=[{
            "id": s.id,
            "name": s.name,
            "latitude": float(s.latitude),
            "longitude": float(s.longitude),
            "address": s.address,
            "city": s.city
        } for s in stations]
    )


@router.post("/readings", response_model=dict)
async def create_reading(
    reading_data: AQIReadingCreate,
    db: Session = Depends(get_db)
):
    """Create a new AQI reading"""
    reading = AQIService.create_reading(db, reading_data)
    return success_response(
        data={
            "id": reading.id,
            "station_id": reading.station_id,
            "aqi": reading.aqi,
            "recorded_at": reading.recorded_at.isoformat()
        },
        message="AQI reading saved successfully"
    )
