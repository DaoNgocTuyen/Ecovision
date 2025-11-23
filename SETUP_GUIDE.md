# 🚀 HƯỚNG DẪN SETUP ĐĂNG NHẬP/ĐĂNG KÝ - ECOVISION

> Hướng dẫn nhanh để setup và chạy hệ thống đăng nhập/đăng ký với SQLite

---

## ✅ ĐÃ HOÀN THÀNH

1. ✅ Tạo SQL schema cho SQLite database
2. ✅ Cập nhật backend để sử dụng SQLite
3. ✅ Tạo API service cho Flutter
4. ✅ Tích hợp API vào Login page
5. ✅ Tích hợp API vào Register page
6. ✅ Tạo script khởi tạo database
7. ✅ Tạo hướng dẫn DB Browser for SQLite

---

## 📋 CÁC BƯỚC SETUP

### Bước 1: Tạo Database SQLite

```bash
cd ecovision_backend
python scripts/init_sqlite_db.py
```

Kết quả: File `ecovision.db` sẽ được tạo trong thư mục `ecovision_backend`

### Bước 2: Tạo User Test (Optional)

```bash
python scripts/create_test_user.py
```

Hoặc tạo user với thông tin tùy chỉnh:
```bash
python scripts/create_test_user.py --email admin@ecovision.com --password admin123 --name "Admin User"
```

### Bước 3: Khởi Động Backend

```bash
cd ecovision_backend
uvicorn app.main:app --reload
```

Backend sẽ chạy tại: **http://localhost:8000**

Kiểm tra:
- Swagger UI: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Bước 4: Cấu Hình Frontend

Mở file: `ecovision_frontend/lib/features/auth/data/services/auth_service.dart`

Cập nhật `baseUrl` nếu cần:
- **Android Emulator**: `http://10.0.2.2:8000/api/v1`
- **iOS Simulator**: `http://localhost:8000/api/v1`
- **Physical Device**: `http://[YOUR_COMPUTER_IP]:8000/api/v1`

### Bước 5: Chạy Flutter App

```bash
cd ecovision_frontend
flutter run
```

---

## 🧪 TEST

### 1. Test Đăng Ký

1. Mở app Flutter
2. Click "Đăng ký ngay"
3. Điền thông tin:
   - Tên: `Test User`
   - Email: `test@example.com`
   - Mật khẩu: `password123`
4. Đồng ý điều khoản
5. Click "Đăng ký"

**Kết quả mong đợi:**
- Hiển thị thông báo "Đăng ký thành công!"
- Tự động quay về trang đăng nhập

### 2. Test Đăng Nhập

1. Trên trang đăng nhập
2. Nhập email và password đã đăng ký
3. Click "Đăng nhập"

**Kết quả mong đợi:**
- Đăng nhập thành công
- Chuyển đến trang Home

### 3. Test API Trực Tiếp

#### Đăng ký:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "name": "Test User"
  }'
```

#### Đăng nhập:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

---

## 📁 CẤU TRÚC FILES

### Backend

```
ecovision_backend/
├── database_schema.sql          # SQL schema cho SQLite
├── scripts/
│   ├── init_sqlite_db.py        # Script khởi tạo database
│   └── create_test_user.py      # Script tạo user test
├── app/
│   ├── config.py                # Config (đã cập nhật cho SQLite)
│   ├── database.py              # Database setup (đã cập nhật)
│   └── auth/
│       ├── routes.py            # API endpoints
│       ├── service.py           # Business logic
│       ├── models.py            # User model
│       └── schemas.py           # Pydantic schemas
└── HUONG_DAN_DB_BROWSER.md     # Hướng dẫn DB Browser
```

### Frontend

```
ecovision_frontend/lib/features/auth/
├── data/
│   ├── models/
│   │   └── auth_models.dart     # Data models
│   └── services/
│       └── auth_service.dart     # API service
└── presentation/
    └── pages/
        ├── login_page.dart      # Login UI (đã tích hợp API)
        └── register_page.dart   # Register UI (đã tích hợp API)
```

---

## 🔍 XEM DATABASE

### Sử dụng DB Browser for SQLite

1. **Tải DB Browser:**
   - https://sqlitebrowser.org/

2. **Mở database:**
   - File → Open Database
   - Chọn: `ecovision_backend/ecovision.db`

3. **Xem dữ liệu:**
   - Tab "Browse Data" → Chọn table `users`
   - Xem danh sách users đã đăng ký

**Xem hướng dẫn chi tiết:** [HUONG_DAN_DB_BROWSER.md](./ecovision_backend/HUONG_DAN_DB_BROWSER.md)

---

## 🐛 TROUBLESHOOTING

### Lỗi: "Connection refused" trong Flutter

**Nguyên nhân:** Backend chưa chạy hoặc URL sai

**Giải pháp:**
1. Kiểm tra backend đang chạy: http://localhost:8000/health
2. Cập nhật `baseUrl` trong `auth_service.dart`:
   - Android Emulator: `http://10.0.2.2:8000/api/v1`
   - Physical Device: Dùng IP máy tính của bạn

### Lỗi: "Database is locked"

**Nguyên nhân:** Database đang được sử dụng

**Giải pháp:**
1. Tắt backend
2. Đóng DB Browser
3. Mở lại

### Lỗi: "Email already registered"

**Nguyên nhân:** Email đã tồn tại trong database

**Giải pháp:**
1. Dùng email khác
2. Hoặc xóa user cũ trong DB Browser

### Lỗi: "Invalid email or password"

**Nguyên nhân:** Email/password sai

**Giải pháp:**
1. Kiểm tra lại email và password
2. Hoặc đăng ký user mới

---

## 📚 TÀI LIỆU THAM KHẢO

- [Backend Database Design](./ecovision_frontend/BACKEND_DATABASE_DESIGN.md)
- [Hướng dẫn DB Browser](./ecovision_backend/HUONG_DAN_DB_BROWSER.md)
- [Backend API Docs](./ecovision_backend/docs/API.md)
- [Backend README SQLite](./ecovision_backend/README_SQLITE.md)

---

## 🎯 NEXT STEPS

Sau khi setup xong:

1. ✅ Test đăng ký/đăng nhập
2. ⏭️ Tích hợp các features khác (AQI, Reports, Chat, etc.)
3. ⏭️ Thêm validation và error handling
4. ⏭️ Thêm refresh token logic
5. ⏭️ Thêm forgot password feature

---

**Last Updated:** 2024-01-15  
**Version:** 1.0.0

