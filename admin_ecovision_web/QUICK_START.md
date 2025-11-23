# ⚡ QUICK START - ADMIN DASHBOARD

## Bước 1: Cài Đặt

```bash
cd admin_ecovision_web
npm install
```

## Bước 2: Chạy Backend

Đảm bảo backend đang chạy:

```bash
cd ../ecovision_backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Bước 3: Chạy Frontend

```bash
cd admin_ecovision_web
npm run dev
```

## Bước 4: Truy Cập

Mở trình duyệt: **http://localhost:3000**

## Tính Năng

### 📊 Dashboard
- AQI trung bình
- Thống kê reports
- Reports theo loại và độ nghiêm trọng

### 📝 Reports
- Danh sách tất cả reports
- Filter và search
- Xem chi tiết với YOLOv8 analysis

### 🗺️ Report Detail
- Hình ảnh với YOLOv8 detections
- Vị trí trên bản đồ
- Phân tích chi tiết
- Cập nhật status

### 📈 AQI Stats
- Biểu đồ AQI theo ngày
- Thống kê tổng quan

## Lưu Ý

- Backend phải chạy trên port 8000
- Frontend chạy trên port 3000
- Proxy đã được cấu hình trong `vite.config.ts`

