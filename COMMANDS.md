# Hướng Dẫn Chạy Dự Án EcoVision

## 📋 Yêu Cầu
- Python 3.11+
- Flutter SDK
- Backend chạy trên port 8000
- Frontend chạy trên port mặc định của Flutter

---

## 🚀 Backend (FastAPI)

### Bật Backend
```powershell
cd ecovision_backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend sẽ chạy tại: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### Tắt Backend
```powershell
Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess | ForEach-Object { Stop-Process -Id $_ -Force }
```

---

## 📱 Frontend (Flutter)

### Bật Frontend
```powershell
cd ecovision_frontend
flutter run
```

### Tắt Frontend
- Nhấn `q` trong terminal đang chạy Flutter
- Hoặc đóng terminal

---

## 🔍 Kiểm Tra Trạng Thái

### Kiểm tra Backend đang chạy
```powershell
netstat -ano | findstr :8000
```

Nếu có kết quả → Backend đang chạy
Nếu không có kết quả → Backend chưa chạy

---

## ⚠️ Lưu Ý

1. **Luôn chạy Backend trước** khi chạy Frontend
2. Backend phải chạy trên `0.0.0.0` để Flutter emulator có thể kết nối
3. Nếu port 8000 bị chiếm, tắt process đang dùng port đó trước
4. Frontend kết nối đến Backend qua: `http://10.0.2.2:8000` (Android emulator) hoặc `http://localhost:8000` (iOS simulator)

---

## 🆘 Xử Lý Lỗi

### Port 8000 đã được sử dụng
```powershell
# Tìm process đang dùng port 8000
netstat -ano | findstr :8000

# Dừng process (thay <PID> bằng số PID từ lệnh trên)
taskkill /PID <PID> /F
```

### Backend không khởi động được
- Kiểm tra đã cài đặt dependencies: `pip install -r requirements.txt`
- Kiểm tra database đã được tạo chưa
- Kiểm tra file `.env` đã được cấu hình

### Frontend không kết nối được Backend
- Kiểm tra Backend đang chạy: `netstat -ano | findstr :8000`
- Kiểm tra URL trong `auth_service.dart` đúng chưa
- Thử restart emulator/simulator
