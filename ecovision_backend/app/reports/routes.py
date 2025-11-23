"""
Report routes
"""
from fastapi import APIRouter, Depends, UploadFile, File, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.auth.dependencies import get_current_user
from app.auth.models import User
from app.reports.schemas import ReportCreate, ReportResponse
from app.reports.service import ReportService
from app.reports.image_handler import process_multiple_images
from app.utils.response import success_response, paginated_response

router = APIRouter()


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_report(
    report_data: ReportCreate,
    images: List[UploadFile] = File(default=[]),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new pollution report"""
    # Process images
    processed_images = []
    if images:
        processed_images = await process_multiple_images(images, run_detection=True)
    
    # Create report
    report = ReportService.create_report(db, current_user, report_data, processed_images)
    
    return success_response(
        data=ReportResponse.from_orm(report).dict(),
        message="Report created successfully"
    )


@router.get("/user", response_model=dict)
async def get_user_reports(
    status: Optional[str] = Query(None, description="Filter by status"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get reports for current user"""
    reports, total = ReportService.get_user_reports(
        db, current_user.id, status, limit, offset
    )
    
    return paginated_response(
        data=[ReportResponse.from_orm(r).dict() for r in reports],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get("/{report_id}", response_model=dict)
async def get_report(
    report_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get report by ID"""
    report = ReportService.get_report_by_id(db, report_id, current_user.id)
    if not report:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Report")
    
    return success_response(data=ReportResponse.from_orm(report).dict())

