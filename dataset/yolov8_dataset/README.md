# YOLOv8 Dataset

Dataset đã được phân loại và đặt tên lại cho YOLOv8.

## Cấu trúc thư mục

```
yolov8_dataset/
├── train/
│   ├── images/     # 79 ảnh training (69.9%)
│   └── labels/     # Thư mục cho annotation files
├── val/
│   ├── images/     # 22 ảnh validation (19.5%)
│   └── labels/     # Thư mục cho annotation files
├── test/
│   ├── images/     # 12 ảnh testing (10.6%)
│   └── labels/     # Thư mục cho annotation files
├── data.yaml       # File cấu hình cho YOLOv8
└── README.md       # File hướng dẫn này
```

## Các class

Dataset gồm 5 class:
- `0: air_pollution` - Ô nhiễm không khí (37 ảnh)
- `1: dust_pollution` - Ô nhiễm khói bụi (4 ảnh)
- `2: industrial_pollution` - Ô nhiễm công nghiệp (4 ảnh)
- `3: waste_pollution` - Ô nhiễm rác thải (41 ảnh)
- `4: water_pollution` - Ô nhiễm nước (27 ảnh)

**Tổng cộng: 113 ảnh**

## Định dạng tên file

Tất cả ảnh đã được đổi tên theo format:
- `{class_name}_{số_thứ_tự}.jpg`
- Ví dụ: `air_pollution_0001.jpg`, `waste_pollution_0023.jpg`

## Sử dụng với YOLOv8

### 1. Training

```bash
yolo detect train data=yolov8_dataset/data.yaml model=yolov8n.pt epochs=100 imgsz=640
```

### 2. Validation

```bash
yolo detect val data=yolov8_dataset/data.yaml model=best.pt
```

### 3. Testing

```bash
yolo detect test data=yolov8_dataset/data.yaml model=best.pt
```

## Annotation

Thư mục `labels/` đã được tạo sẵn cho các file annotation YOLO format. 
Bạn cần tạo các file `.txt` annotation tương ứng với mỗi ảnh:
- Format: `class_id center_x center_y width height` (normalized coordinates)
- Mỗi dòng là một object trong ảnh

Ví dụ: `air_pollution_0001.txt` chứa:
```
0 0.5 0.5 0.3 0.4
```

## Ghi chú

- Tất cả ảnh đã được chuyển đổi sang định dạng JPG
- Ảnh gốc (webp, png, v.v.) đã được chuyển đổi và tối ưu hóa
- Dataset đã được xáo trộn ngẫu nhiên trước khi chia train/val/test
- Random seed = 42 để có thể reproduce

