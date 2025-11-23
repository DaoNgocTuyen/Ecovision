# 📘 HƯỚNG DẪN TẠO DATABASE SQLITE BẰNG DB BROWSER FOR SQLITE

> Hướng dẫn chi tiết cách tạo và quản lý database SQLite cho EcoVision Backend

---

## 📋 MỤC LỤC

1. [Cài Đặt DB Browser for SQLite](#cài-đặt-db-browser-for-sqlite)
2. [Tạo Database Mới](#tạo-database-mới)
3. [Import Schema](#import-schema)
4. [Kiểm Tra Database](#kiểm-tra-database)
5. [Quản Lý Dữ Liệu](#quản-lý-dữ-liệu)
6. [Troubleshooting](#troubleshooting)

---

## 🔧 CÀI ĐẶT DB BROWSER FOR SQLITE

### Bước 1: Tải DB Browser for SQLite

1. Truy cập: https://sqlitebrowser.org/
2. Tải phiên bản phù hợp với hệ điều hành của bạn:
   - **Windows**: `DB.Browser.for.SQLite-*.exe`
   - **macOS**: `DB.Browser.for.SQLite-*.dmg`
   - **Linux**: `DB.Browser.for.SQLite-*.AppImage`

### Bước 2: Cài Đặt

- **Windows**: Chạy file `.exe` và làm theo hướng dẫn
- **macOS**: Mở file `.dmg`, kéo ứng dụng vào thư mục Applications
- **Linux**: Cấp quyền thực thi: `chmod +x DB.Browser.for.SQLite-*.AppImage`

---

## 🆕 TẠO DATABASE MỚI

### Cách 1: Tạo Database Từ Script Python (Khuyến nghị)

1. **Mở Terminal/Command Prompt** trong thư mục `ecovision_backend`

2. **Chạy script khởi tạo:**
   ```bash
   python scripts/init_sqlite_db.py
   ```

3. **Kết quả:**
   ```
   📦 Initializing SQLite database...
      Schema file: .../database_schema.sql
      Database file: .../ecovision.db
   ✅ Database initialized successfully!
      Database location: .../ecovision.db
   
   📊 Created 11 tables:
      - users
      - aqi_stations
      - aqi_readings
      - reports
      - report_images
      - report_responses
      - messages
      - routes
      - user_routes
      - recommendations
      - user_settings
   ```

4. **Mở database trong DB Browser:**
   - Mở DB Browser for SQLite
   - Click **"Open Database"**
   - Chọn file `ecovision.db` trong thư mục `ecovision_backend`

### Cách 2: Tạo Database Thủ Công

1. **Mở DB Browser for SQLite**

2. **Tạo database mới:**
   - Click **"New Database"**
   - Chọn thư mục `ecovision_backend`
   - Đặt tên: `ecovision.db`
   - Click **"Save"**

3. **Import schema:**
   - Click tab **"Execute SQL"**
   - Click **"Open SQL File"** (hoặc File → Import → Database from SQL file)
   - Chọn file `database_schema.sql`
   - Click **"Execute SQL"** (F5)
   - Xác nhận: **"Yes"**

---

## 📊 KIỂM TRA DATABASE

### 1. Xem Danh Sách Tables

1. Click tab **"Database Structure"** (bên trái)
2. Bạn sẽ thấy 11 tables:
   - `users`
   - `aqi_stations`
   - `aqi_readings`
   - `reports`
   - `report_images`
   - `report_responses`
   - `messages`
   - `routes`
   - `user_routes`
   - `recommendations`
   - `user_settings`

### 2. Xem Cấu Trúc Table

1. Click vào table (VD: `users`)
2. Click tab **"Database Structure"**
3. Xem các cột (columns) và kiểu dữ liệu

### 3. Kiểm Tra Indexes

1. Mở rộng table trong **"Database Structure"**
2. Xem các indexes đã tạo (VD: `idx_users_email`)

### 4. Kiểm Tra Foreign Keys

1. Click tab **"Execute SQL"**
2. Chạy query:
   ```sql
   PRAGMA foreign_key_list(users);
   ```

---

## 💾 QUẢN LÝ DỮ LIỆU

### 1. Xem Dữ Liệu

1. Click tab **"Browse Data"**
2. Chọn table từ dropdown
3. Xem dữ liệu trong bảng

### 2. Thêm Dữ Liệu Thủ Công

#### Cách 1: Sử dụng GUI

1. Click tab **"Browse Data"**
2. Chọn table (VD: `users`)
3. Click **"New Record"** (hoặc nút +)
4. Điền thông tin:
   - `id`: Click **"Generate"** để tạo UUID
   - `email`: VD: `test@example.com`
   - `password_hash`: Cần hash password bằng bcrypt (xem bên dưới)
   - `name`: VD: `Test User`
   - `is_active`: `1` (true)
5. Click **"Write Changes"**

#### Cách 2: Sử dụng SQL

1. Click tab **"Execute SQL"**
2. Chạy query:
   ```sql
   INSERT INTO users (id, email, password_hash, name, is_active)
   VALUES (
       '550e8400-e29b-41d4-a716-446655440000',
       'admin@ecovision.com',
       '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyY5Y5Y5Y5Y5', -- password: admin123
       'Admin User',
       1
   );
   ```

### 3. Tạo User Test (Có Password Hash)

**Lưu ý:** Password phải được hash bằng bcrypt. Có 2 cách:

#### Cách 1: Sử dụng Python Script

Tạo file `scripts/create_test_user.py`:

```python
from app.core.security import get_password_hash
from app.database import SessionLocal
from app.auth.models import User
import uuid

db = SessionLocal()

# Tạo user test
user = User(
    id=str(uuid.uuid4()),
    email="test@example.com",
    password_hash=get_password_hash("password123"),
    name="Test User",
    is_active=True
)

db.add(user)
db.commit()
print(f"✅ Created user: {user.email}")
db.close()
```

Chạy:
```bash
python scripts/create_test_user.py
```

#### Cách 2: Sử dụng Backend API

1. Khởi động backend:
   ```bash
   cd ecovision_backend
   uvicorn app.main:app --reload
   ```

2. Đăng ký user qua API:
   ```bash
   curl -X POST "http://localhost:8000/api/v1/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "email": "test@example.com",
       "password": "password123",
       "name": "Test User"
     }'
   ```

### 4. Xóa Dữ Liệu

1. Click tab **"Browse Data"**
2. Chọn table
3. Click vào row cần xóa
4. Click **"Delete Record"** (hoặc nút -)
5. Click **"Write Changes"**

Hoặc dùng SQL:
```sql
DELETE FROM users WHERE email = 'test@example.com';
```

### 5. Cập Nhật Dữ Liệu

1. Click tab **"Browse Data"**
2. Chọn table
3. Click vào cell cần sửa
4. Sửa giá trị
5. Click **"Write Changes"**

---

## 🔍 QUERY DỮ LIỆU

### 1. Chạy Query SQL

1. Click tab **"Execute SQL"**
2. Nhập SQL query:
   ```sql
   SELECT * FROM users;
   ```
3. Click **"Execute SQL"** (F5)

### 2. Một Số Query Hữu Ích

#### Xem tất cả users:
```sql
SELECT id, email, name, is_active, created_at 
FROM users;
```

#### Đếm số users:
```sql
SELECT COUNT(*) as total_users FROM users;
```

#### Xem users mới nhất:
```sql
SELECT * FROM users 
ORDER BY created_at DESC 
LIMIT 10;
```

#### Xem reports:
```sql
SELECT r.*, u.email, u.name as user_name
FROM reports r
JOIN users u ON r.user_id = u.id
ORDER BY r.created_at DESC;
```

---

## 🔐 BẢO MẬT & BACKUP

### 1. Backup Database

1. Click **File → Export → Database to SQL file**
2. Chọn thư mục lưu
3. Đặt tên: `ecovision_backup_YYYY-MM-DD.sql`
4. Click **"Save"**

### 2. Restore Database

1. Click **File → Import → Database from SQL file**
2. Chọn file backup
3. Click **"Open"**

### 3. Compact Database

Để giảm kích thước file:
1. Click **File → Compact Database**

---

## 🐛 TROUBLESHOOTING

### Lỗi: "Foreign key constraint failed"

**Nguyên nhân:** Đang xóa record có foreign key reference

**Giải pháp:**
1. Xóa các record con trước (VD: `report_images` trước `reports`)
2. Hoặc tắt foreign key check tạm thời:
   ```sql
   PRAGMA foreign_keys = OFF;
   -- Your DELETE/UPDATE queries
   PRAGMA foreign_keys = ON;
   ```

### Lỗi: "Database is locked"

**Nguyên nhân:** Database đang được sử dụng bởi backend

**Giải pháp:**
1. Tắt backend server
2. Đóng DB Browser
3. Mở lại DB Browser

### Lỗi: "No such table"

**Nguyên nhân:** Chưa import schema

**Giải pháp:**
1. Chạy lại script: `python scripts/init_sqlite_db.py`
2. Hoặc import file `database_schema.sql` thủ công

### Database không hiển thị tables

**Giải pháp:**
1. Click **"Refresh"** trong tab Database Structure
2. Hoặc đóng và mở lại database

---

## 📝 LƯU Ý QUAN TRỌNG

1. **Password Hash:**
   - Không được lưu password dạng plain text
   - Phải dùng bcrypt hash (backend tự động xử lý)

2. **UUID:**
   - Tất cả `id` phải là UUID v4
   - Có thể generate trong DB Browser hoặc dùng Python: `str(uuid.uuid4())`

3. **Timestamps:**
   - `created_at` và `updated_at` tự động được set
   - Format: `YYYY-MM-DD HH:MM:SS`

4. **Boolean Values:**
   - SQLite không có kiểu BOOLEAN
   - Dùng INTEGER: `1` = true, `0` = false

5. **Foreign Keys:**
   - Đảm bảo `PRAGMA foreign_keys = ON` đã được bật
   - Backend tự động bật khi kết nối

---

## 🚀 NEXT STEPS

Sau khi tạo database:

1. **Khởi động backend:**
   ```bash
   cd ecovision_backend
   uvicorn app.main:app --reload
   ```

2. **Kiểm tra API:**
   - Mở: http://localhost:8000/docs
   - Test endpoint: `POST /api/v1/auth/register`

3. **Test từ Flutter app:**
   - Cập nhật `baseUrl` trong `auth_service.dart` nếu cần
   - Chạy app và thử đăng ký/đăng nhập

---

## 📚 TÀI LIỆU THAM KHẢO

- [DB Browser for SQLite Documentation](https://github.com/sqlitebrowser/sqlitebrowser/wiki)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [SQLite Tutorial](https://www.sqlitetutorial.net/)

---

**Last Updated:** 2024-01-15  
**Version:** 1.0.0

