"""
Admin dashboard routes
"""
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.auth.models import User
from app.admin.dependencies import get_admin_user
from app.reports.models import Report, ReportImage, ReportResponse
from app.aqi.models import AQIReading, AQIStation
from app.utils.response import success_response, paginated_response
import json

router = APIRouter()


@router.get("/dashboard/stats", response_model=dict)
async def get_dashboard_stats(
    current_user: Optional[User] = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get dashboard statistics"""
    # TODO: Add admin role check
    
    # AQI Statistics
    aqi_stats = db.query(
        func.avg(AQIReading.aqi).label('avg_aqi'),
        func.max(AQIReading.aqi).label('max_aqi'),
        func.min(AQIReading.aqi).label('min_aqi'),
        func.count(AQIReading.id).label('total_readings')
    ).filter(
        AQIReading.recorded_at >= datetime.now() - timedelta(days=1)
    ).first()
    
    # Report Statistics
    total_reports = db.query(func.count(Report.id)).scalar()
    pending_reports = db.query(func.count(Report.id)).filter(Report.status == 'pending').scalar()
    resolved_reports = db.query(func.count(Report.id)).filter(Report.status == 'resolved').scalar()
    
    # Reports by type
    reports_by_type = db.query(
        Report.type,
        func.count(Report.id).label('count')
    ).group_by(Report.type).all()
    
    # Reports by severity
    reports_by_severity = db.query(
        Report.severity,
        func.count(Report.id).label('count')
    ).group_by(Report.severity).all()
    
    return success_response(
        data={
            "aqi": {
                "average": float(aqi_stats.avg_aqi) if aqi_stats.avg_aqi else 0,
                "max": int(aqi_stats.max_aqi) if aqi_stats.max_aqi else 0,
                "min": int(aqi_stats.min_aqi) if aqi_stats.min_aqi else 0,
                "total_readings": aqi_stats.total_readings or 0
            },
            "reports": {
                "total": total_reports,
                "pending": pending_reports,
                "resolved": resolved_reports,
                "by_type": {r.type: r.count for r in reports_by_type},
                "by_severity": {r.severity: r.count for r in reports_by_severity}
            }
        }
    )


@router.get("/reports", response_model=dict)
async def get_all_reports(
    status: Optional[str] = Query(None, description="Filter by status"),
    type: Optional[str] = Query(None, description="Filter by pollution type"),
    severity: Optional[str] = Query(None, description="Filter by severity"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: Optional[User] = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get all reports for admin (with YOLOv8 detections)"""
    # TODO: Add admin role check
    
    query = db.query(Report)
    
    if status:
        query = query.filter(Report.status == status)
    if type:
        query = query.filter(Report.type == type)
    if severity:
        query = query.filter(Report.severity == severity)
    
    total = query.count()
    reports = query.order_by(desc(Report.created_at)).offset(offset).limit(limit).all()
    
    # Format reports with images and YOLO detections
    reports_data = []
    for report in reports:
        # Get images with YOLO detections
        images = db.query(ReportImage).filter(
            ReportImage.report_id == report.id
        ).order_by(ReportImage.order_index).all()
        
        images_data = []
        for img in images:
            detections = []
            if img.yolo_detections:
                try:
                    # Parse YOLO detections (stored as string)
                    detections = json.loads(img.yolo_detections) if isinstance(img.yolo_detections, str) else img.yolo_detections
                except:
                    detections = []
            
            images_data.append({
                "id": img.id,
                "image_url": img.image_url,
                "thumbnail_url": img.thumbnail_url,
                "order_index": img.order_index,
                "yolo_detections": detections  # Array of {class, class_name, confidence, bbox}
            })
        
        # Get user info
        user = db.query(User).filter(User.id == report.user_id).first()
        
        reports_data.append({
            "id": report.id,
            "type": report.type,
            "description": report.description,
            "latitude": float(report.latitude),
            "longitude": float(report.longitude),
            "address": report.address,
            "severity": report.severity,
            "status": report.status,
            "tracking_code": report.tracking_code,
            "created_at": report.created_at.isoformat() if report.created_at else None,
            "updated_at": report.updated_at.isoformat() if report.updated_at else None,
            "user": {
                "id": user.id if user else None,
                "name": user.name if user else None,
                "email": user.email if user else None
            },
            "images": images_data
        })
    
    return paginated_response(
        data=reports_data,
        total=total,
        limit=limit,
        offset=offset
    )


@router.get("/reports/{report_id}", response_model=dict)
async def get_report_detail(
    report_id: str,
    current_user: Optional[User] = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get detailed report information with YOLOv8 analysis"""
    # TODO: Add admin role check
    
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Report")
    
    # Get images with YOLO detections
    images = db.query(ReportImage).filter(
        ReportImage.report_id == report.id
    ).order_by(ReportImage.order_index).all()
    
    images_data = []
    all_detections = []
    
    for img in images:
        detections = []
        if img.yolo_detections:
            try:
                detections = json.loads(img.yolo_detections) if isinstance(img.yolo_detections, str) else img.yolo_detections
            except:
                detections = []
        
        all_detections.extend(detections)
        
        images_data.append({
            "id": img.id,
            "image_url": img.image_url,
            "thumbnail_url": img.thumbnail_url,
            "order_index": img.order_index,
            "yolo_detections": detections
        })
    
    # Analyze YOLO detections
    detection_summary = {}
    for det in all_detections:
        class_name = det.get('class_name', 'unknown')
        if class_name not in detection_summary:
            detection_summary[class_name] = {
                "count": 0,
                "avg_confidence": 0,
                "max_confidence": 0
            }
        detection_summary[class_name]["count"] += 1
        conf = det.get('confidence', 0)
        detection_summary[class_name]["avg_confidence"] += conf
        detection_summary[class_name]["max_confidence"] = max(
            detection_summary[class_name]["max_confidence"], conf
        )
    
    # Calculate average confidence
    for class_name in detection_summary:
        count = detection_summary[class_name]["count"]
        detection_summary[class_name]["avg_confidence"] /= count
    
    # Get user info
    user = db.query(User).filter(User.id == report.user_id).first()
    
    # Get responses
    responses = db.query(ReportResponse).filter(
        ReportResponse.report_id == report.id
    ).order_by(desc(ReportResponse.created_at)).all()
    
    return success_response(
        data={
            "id": report.id,
            "type": report.type,
            "description": report.description,
            "latitude": float(report.latitude),
            "longitude": float(report.longitude),
            "address": report.address,
            "severity": report.severity,
            "status": report.status,
            "tracking_code": report.tracking_code,
            "created_at": report.created_at.isoformat() if report.created_at else None,
            "updated_at": report.updated_at.isoformat() if report.updated_at else None,
            "user": {
                "id": user.id if user else None,
                "name": user.name if user else None,
                "email": user.email if user else None
            },
            "images": images_data,
            "yolo_analysis": {
                "total_detections": len(all_detections),
                "detection_summary": detection_summary,
                "detected_classes": list(detection_summary.keys())
            },
            "responses": [
                {
                    "id": r.id,
                    "message": r.message,
                    "status": r.status,
                    "created_at": r.created_at.isoformat() if r.created_at else None
                }
                for r in responses
            ]
        }
    )


@router.put("/reports/{report_id}/status", response_model=dict)
async def update_report_status(
    report_id: str,
    new_status: str = Query(..., description="New status: pending, reviewing, resolved, rejected"),
    message: Optional[str] = Query(None, description="Response message"),
    current_user: Optional[User] = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Update report status (admin only)"""
    # TODO: Add admin role check
    
    from app.reports.service import ReportService
    
    report = ReportService.update_report_status(
        db, report_id, new_status, current_user.id, message
    )
    
    if not report:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Report")
    
    return success_response(
        data={"id": report.id, "status": report.status},
        message="Report status updated successfully"
    )


@router.get("/aqi/stats", response_model=dict)
async def get_aqi_stats(
    days: int = Query(7, ge=1, le=30, description="Number of days"),
    current_user: Optional[User] = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get AQI statistics for dashboard"""
    # TODO: Add admin role check
    
    start_date = datetime.now() - timedelta(days=days)
    
    # Average AQI by day
    daily_aqi = db.query(
        func.date(AQIReading.recorded_at).label('date'),
        func.avg(AQIReading.aqi).label('avg_aqi'),
        func.max(AQIReading.aqi).label('max_aqi'),
        func.min(AQIReading.aqi).label('min_aqi')
    ).filter(
        AQIReading.recorded_at >= start_date
    ).group_by(
        func.date(AQIReading.recorded_at)
    ).order_by(
        func.date(AQIReading.recorded_at)
    ).all()
    
    # Overall statistics
    overall = db.query(
        func.avg(AQIReading.aqi).label('avg_aqi'),
        func.max(AQIReading.aqi).label('max_aqi'),
        func.min(AQIReading.aqi).label('min_aqi'),
        func.count(AQIReading.id).label('total_readings')
    ).filter(
        AQIReading.recorded_at >= start_date
    ).first()
    
    return success_response(
        data={
            "period_days": days,
            "overall": {
                "average": float(overall.avg_aqi) if overall.avg_aqi else 0,
                "max": int(overall.max_aqi) if overall.max_aqi else 0,
                "min": int(overall.min_aqi) if overall.min_aqi else 0,
                "total_readings": overall.total_readings or 0
            },
            "daily": [
                {
                    "date": str(daily.date),
                    "average": float(daily.avg_aqi) if daily.avg_aqi else 0,
                    "max": int(daily.max_aqi) if daily.max_aqi else 0,
                    "min": int(daily.min_aqi) if daily.min_aqi else 0
                }
                for daily in daily_aqi
            ]
        }
    )

