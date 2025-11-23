"""
Image handling for reports
"""
from typing import List, Optional
from fastapi import UploadFile
from PIL import Image
import io
from app.utils.file_handler import save_uploaded_file, compress_image
from app.reports.yolo_detector import get_detector


async def process_report_image(
    file: UploadFile,
    run_detection: bool = True
) -> dict:
    """
    Process uploaded report image:
    - Save file
    - Compress if needed
    - Run YOLO detection if requested
    """
    # Save original file
    file_path = await save_uploaded_file(file, subdirectory="reports")
    
    # Read file for processing
    file.seek(0)
    image_data = await file.read()
    
    # Compress image
    compressed_data = await compress_image(image_data, max_size=1024 * 1024)  # 1MB
    
    # Save compressed version
    # TODO: Save compressed version to CDN/storage
    
    # Run YOLO detection
    detections = []
    if run_detection:
        detector = get_detector()
        detections = detector.detect_from_bytes(compressed_data)
    
    return {
        "image_url": f"/uploads/reports/{file_path}",
        "thumbnail_url": None,  # TODO: Generate thumbnail
        "detections": detections
    }


async def process_multiple_images(
    files: List[UploadFile],
    run_detection: bool = True
) -> List[dict]:
    """Process multiple report images"""
    results = []
    for i, file in enumerate(files):
        result = await process_report_image(file, run_detection)
        result["order_index"] = i
        results.append(result)
    return results

