# 🗄️ ECOVISION BACKEND - SQLITE SETUP

> Hướng dẫn nhanh để setup và chạy EcoVision Backend với SQLite

## 🚀 QUICK START

### 1. Tạo Database

```bash
cd ecovision_backend
python scripts/init_sqlite_db.py
```

File database sẽ được tạo tại: `ecovision_backend/ecovision.db`

### 2. Tạo User Test (Optional)

```bash
python scripts/create_test_user.py
```

Hoặc với thông tin tùy chỉnh:
```bash
python scripts/create_test_user.py --email admin@ecovision.com --password admin123 --name "Admin User"
```

### 3. Khởi Động Backend

```bash
uvicorn app.main:app --reload
```

Backend sẽ chạy tại: http://localhost:8000

### 4. Kiểm Tra API

- Swagger UI: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## 📝 CẤU HÌNH

Database URL mặc định: `sqlite:///./ecovision.db`

Có thể thay đổi trong file `.env`:
```
DATABASE_URL=sqlite:///./ecovision.db
```

## 🔍 XEM DATABASE

Sử dụng DB Browser for SQLite:
1. Tải: https://sqlitebrowser.org/
2. Mở file: `ecovision_backend/ecovision.db`

Xem hướng dẫn chi tiết: [HUONG_DAN_DB_BROWSER.md](./HUONG_DAN_DB_BROWSER.md)

## 🧪 TEST API

### Đăng ký User

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "name": "Test User"
  }'
```

### Đăng nhập

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

## 📚 TÀI LIỆU

- [Database Schema](./database_schema.sql)
- [Hướng dẫn DB Browser](./HUONG_DAN_DB_BROWSER.md)
- [API Documentation](./docs/API.md)

