"""
Pydantic schemas for reports
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ReportBase(BaseModel):
    """Base report schema"""
    type: str = Field(..., description="Type of pollution")
    description: Optional[str] = None
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    address: Optional[str] = None
    severity: str = Field("medium", pattern="^(low|medium|high|critical)$")


class ReportCreate(ReportBase):
    """Schema for creating report"""
    pass


class ReportImageResponse(BaseModel):
    """Schema for report image response"""
    id: str
    image_url: str
    thumbnail_url: Optional[str] = None
    order_index: int
    yolo_detections: Optional[dict] = None
    
    class Config:
        from_attributes = True


class ReportResponse(BaseModel):
    """Schema for report response"""
    id: str
    user_id: str
    type: str
    description: Optional[str] = None
    latitude: float
    longitude: float
    address: Optional[str] = None
    severity: str
    status: str
    tracking_code: Optional[str] = None
    images: List[ReportImageResponse] = []
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ReportListResponse(BaseModel):
    """Schema for report list response"""
    reports: List[ReportResponse]
    total: int
    limit: int
    offset: int

