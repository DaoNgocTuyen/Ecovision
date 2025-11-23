"""
YOLOv8 object detection for pollution reports
"""
from typing import List, Dict, Optional
from pathlib import Path
import io
import torch
from ultralytics import YOLO
from PIL import Image
from app.config import settings
import json


class YOLODetector:
    """YOLOv8 detector for pollution detection"""
    
    def __init__(self):
        self.model: Optional[YOLO] = None
        self.model_path = Path(settings.YOLO_MODEL_PATH)
        self._load_model()
    
    def _load_model(self):
        """Load YOLOv8 model"""
        try:
            if self.model_path.exists():
                self.model = YOLO(str(self.model_path))
            else:
                # Fallback to pretrained model if custom model not found
                self.model = YOLO("yolov8n.pt")
        except Exception as e:
            print(f"Error loading YOLO model: {e}")
            self.model = None
    
    def detect(self, image_path: str) -> List[Dict]:
        """
        Detect objects in image
        Returns list of detections with class, confidence, bbox
        """
        if self.model is None:
            return []
        
        try:
            # Run inference
            results = self.model(image_path)
            
            detections = []
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    detection = {
                        "class": int(box.cls[0]),
                        "class_name": self.model.names[int(box.cls[0])],
                        "confidence": float(box.conf[0]),
                        "bbox": box.xyxy[0].tolist()  # [x1, y1, x2, y2]
                    }
                    detections.append(detection)
            
            return detections
        except Exception as e:
            print(f"Error during detection: {e}")
            return []
    
    def detect_from_bytes(self, image_bytes: bytes) -> List[Dict]:
        """Detect objects from image bytes"""
        if self.model is None:
            return []
        
        try:
            # Convert bytes to PIL Image
            image = Image.open(io.BytesIO(image_bytes))
            
            # Run inference
            results = self.model(image)
            
            detections = []
            for result in results:
                boxes = result.boxes
                for box in boxes:
                    detection = {
                        "class": int(box.cls[0]),
                        "class_name": self.model.names[int(box.cls[0])],
                        "confidence": float(box.conf[0]),
                        "bbox": box.xyxy[0].tolist()
                    }
                    detections.append(detection)
            
            return detections
        except Exception as e:
            print(f"Error during detection from bytes: {e}")
            return []


# Global detector instance
detector = YOLODetector()


def get_detector() -> YOLODetector:
    """Get YOLO detector instance"""
    return detector

