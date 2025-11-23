# 🗄️ THIẾT KẾ DATABASE & BACKEND - ECOVISION

> Tài liệu tổng hợp Frontend và thiết kế Database Schema (ERD) cho Backend Developer

---

## 📋 MỤC LỤC

1. [Tổng Quan Frontend](#tổng-quan-frontend)
2. [ERD Diagram](#erd-diagram)
3. [Database Schema](#database-schema)
4. [Các Chỉ Số & Metrics](#các-chỉ-số--metrics)
5. [API Endpoints Summary](#api-endpoints-summary)

---

## 🎯 TỔNG QUAN FRONTEND

### Features Đã Hoàn Thành

#### 1. **Authentication (Xác thực)**
- ✅ Login Page (Đăng nhập)
- ✅ Register Page (Đăng ký)
- ✅ Forgot Password Page (Quên mật khẩu)
- ⚠️ Chưa tích hợp API (chỉ có UI)

#### 2. **Home (Trang chủ)**
- ✅ Air Quality Card (AQI, nhiệt độ, độ ẩm)
- ✅ Weekly Trend Chart (Xu hướng 7 ngày)
- ✅ AI Recommendations (3 khuyến nghị)
- ✅ Đang dùng AQICN API (bên thứ 3)
- ✅ Cache 15 phút

#### 3. **Map (Bản đồ)**
- ✅ OpenStreetMap (free, no API key)
- ✅ 3 Routes với AQI colors
- ✅ 3 Strategies: Sạch nhất / Nhanh nhất / Cân bằng
- ✅ Search bar (có thể gõ)
- ✅ Route cards với details
- ⚠️ Đang dùng mock data

#### 4. **Report (Báo cáo ô nhiễm)**
- ✅ Form báo cáo với 6 loại ô nhiễm
- ✅ Chọn vị trí (GPS)
- ✅ Mô tả + hình ảnh (multiple)
- ✅ Hiển thị báo cáo gần đây
- ⚠️ Đang dùng mock data

#### 5. **Chat (AI Chatbot)**
- ✅ Chat interface với message bubbles
- ✅ Suggested questions
- ✅ Action buttons trong bot messages
- ✅ Typing indicator
- ⚠️ Đang dùng mock responses

#### 6. **Profile (Hồ sơ)**
- ✅ Profile header với avatar
- ✅ Activity stats (reports, usage days, streak)
- ✅ Settings (notifications, location, reminders)
- ✅ Favorite location
- ✅ Info section
- ⚠️ Đang dùng mock data

---

## 📊 ERD DIAGRAM

```
┌─────────────────────────────────────────────────────────────────┐
│                         ECOVISION DATABASE                       │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│    users     │
├──────────────┤
│ id (PK)      │
│ email (UK)   │
│ password     │
│ name         │
│ phone        │
│ avatar_url   │
│ created_at   │
│ updated_at   │
└──────┬───────┘
       │
       │ 1:N
       │
       ├─────────────────┬──────────────────┬──────────────────┐
       │                 │                  │                  │
       ▼                 ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   reports    │  │   messages   │  │ user_routes  │  │ user_settings│
├──────────────┤  ├──────────────┤  ├──────────────┤  ├──────────────┤
│ id (PK)      │  │ id (PK)      │  │ id (PK)      │  │ id (PK)      │
│ user_id (FK) │  │ user_id (FK) │  │ user_id (FK) │  │ user_id (FK) │
│ type         │  │ content      │  │ route_id     │  │ notifications│
│ description  │  │ is_user      │  │ saved_at     │  │ location     │
│ location_lat│  │ timestamp    │  │              │  │ language     │
│ location_lon│  │              │  │              │  │              │
│ address      │  │              │  │              │  │              │
│ severity     │  │              │  │              │  │              │
│ status       │  │              │  │              │  │              │
│ created_at   │  │              │  │              │  │              │
│ updated_at   │  │              │  │              │  │              │
└──────┬───────┘  └──────────────┘  └──────────────┘  └──────────────┘
       │
       │ 1:N
       │
       ▼
┌──────────────┐
│report_images │
├──────────────┤
│ id (PK)      │
│ report_id(FK)│
│ image_url    │
│ order        │
│ created_at   │
└──────────────┘

┌──────────────┐
│report_responses│
├──────────────┤
│ id (PK)      │
│ report_id(FK)│
│ responder_id │
│ message      │
│ status       │
│ created_at   │
└──────────────┘

┌──────────────┐
│  aqi_stations│
├──────────────┤
│ id (PK)      │
│ name         │
│ latitude     │
│ longitude    │
│ address      │
│ is_active    │
│ created_at   │
└──────┬───────┘
       │
       │ 1:N
       │
       ▼
┌──────────────┐
│  aqi_readings│
├──────────────┤
│ id (PK)      │
│ station_id(FK)│
│ aqi          │
│ pm25         │
│ pm10         │
│ o3           │
│ no2          │
│ so2          │
│ co           │
│ temperature  │
│ humidity     │
│ pressure     │
│ wind_speed   │
│ recorded_at  │
│ created_at   │
└──────────────┘

┌──────────────┐
│    routes    │
├──────────────┤
│ id (PK)      │
│ start_lat    │
│ start_lon    │
│ end_lat      │
│ end_lon      │
│ start_address│
│ end_address  │
│ strategy     │
│ avg_aqi      │
│ max_aqi      │
│ distance_km  │
│ duration_min │
│ coordinates  │ (JSON)
│ segment_aqis │ (JSON)
│ created_at   │
└──────────────┘

┌──────────────┐
│recommendations│
├──────────────┤
│ id (PK)      │
│ user_id (FK) │
│ type         │
│ title        │
│ description  │
│ time_range   │
│ icon         │
│ priority     │
│ is_read      │
│ created_at   │
└──────────────┘
```

---

## 🗃️ DATABASE SCHEMA CHI TIẾT

### 1. **users** (Người dùng)

```sql
CREATE TABLE users (
    id VARCHAR(36) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    avatar_url TEXT,
    email_verified_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email)
);
```

**Fields:**
- `id`: UUID v4
- `email`: Unique, required
- `password_hash`: Bcrypt hashed
- `name`: Full name
- `phone`: Optional
- `avatar_url`: CDN URL

---

### 2. **aqi_stations** (Trạm đo AQI)

```sql
CREATE TABLE aqi_stations (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    latitude DECIMAL(10, 8) NOT NULL,
    longitude DECIMAL(11, 8) NOT NULL,
    address TEXT,
    city VARCHAR(100),
    district VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_location (latitude, longitude),
    INDEX idx_city (city)
);
```

**Fields:**
- `id`: UUID v4
- `name`: Tên trạm (VD: "Trạm Sơn Trà")
- `latitude`, `longitude`: GPS coordinates
- `address`: Địa chỉ chi tiết
- `city`, `district`: Phân cấp địa lý
- `is_active`: Trạm còn hoạt động không

---

### 3. **aqi_readings** (Dữ liệu AQI)

```sql
CREATE TABLE aqi_readings (
    id VARCHAR(36) PRIMARY KEY,
    station_id VARCHAR(36) NOT NULL,
    aqi INT NOT NULL,
    pm25 DECIMAL(6, 2),
    pm10 DECIMAL(6, 2),
    o3 DECIMAL(6, 2),
    no2 DECIMAL(6, 2),
    so2 DECIMAL(6, 2),
    co DECIMAL(6, 2),
    temperature DECIMAL(5, 2),
    humidity DECIMAL(5, 2),
    pressure DECIMAL(7, 2),
    wind_speed DECIMAL(5, 2),
    recorded_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (station_id) REFERENCES aqi_stations(id) ON DELETE CASCADE,
    INDEX idx_station_time (station_id, recorded_at),
    INDEX idx_recorded_at (recorded_at)
);
```

**Fields:**
- `id`: UUID v4
- `station_id`: FK to aqi_stations
- `aqi`: Air Quality Index (0-500)
- `pm25`, `pm10`: Particulate matter
- `o3`, `no2`, `so2`, `co`: Gases
- `temperature`, `humidity`, `pressure`, `wind_speed`: Weather
- `recorded_at`: Thời gian đo (có thể khác created_at)

**Lưu ý:**
- Lưu dữ liệu mỗi 15 phút
- Giữ lịch sử ít nhất 1 năm
- Partition theo tháng để query nhanh

---

### 4. **reports** (Báo cáo ô nhiễm)

```sql
CREATE TABLE reports (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    type VARCHAR(50) NOT NULL, -- 'air_pollution', 'water_pollution', 'trash', etc.
    description TEXT,
    latitude DECIMAL(10, 8) NOT NULL,
    longitude DECIMAL(11, 8) NOT NULL,
    address TEXT,
    severity VARCHAR(20) DEFAULT 'medium', -- 'low', 'medium', 'high', 'critical'
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'reviewing', 'resolved', 'rejected'
    tracking_code VARCHAR(20) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user (user_id),
    INDEX idx_status (status),
    INDEX idx_location (latitude, longitude),
    INDEX idx_created_at (created_at)
);
```

**Fields:**
- `id`: UUID v4
- `user_id`: FK to users
- `type`: Loại ô nhiễm (6 loại)
- `description`: Mô tả chi tiết
- `latitude`, `longitude`: GPS coordinates
- `address`: Địa chỉ (geocoded)
- `severity`: Mức độ nghiêm trọng
- `status`: Trạng thái xử lý
- `tracking_code`: Mã theo dõi (VD: "ECO-2024-001234")

---

### 5. **report_images** (Hình ảnh báo cáo)

```sql
CREATE TABLE report_images (
    id VARCHAR(36) PRIMARY KEY,
    report_id VARCHAR(36) NOT NULL,
    image_url TEXT NOT NULL,
    thumbnail_url TEXT,
    order_index INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (report_id) REFERENCES reports(id) ON DELETE CASCADE,
    INDEX idx_report (report_id)
);
```

**Fields:**
- `id`: UUID v4
- `report_id`: FK to reports
- `image_url`: CDN URL (full size)
- `thumbnail_url`: CDN URL (thumbnail)
- `order_index`: Thứ tự hiển thị

**Lưu ý:**
- Max 5 images per report
- Compress images: max 1MB per image
- Store in CDN (S3, Cloudinary, etc.)

---

### 6. **report_responses** (Phản hồi báo cáo)

```sql
CREATE TABLE report_responses (
    id VARCHAR(36) PRIMARY KEY,
    report_id VARCHAR(36) NOT NULL,
    responder_id VARCHAR(36), -- Admin/Staff user_id
    message TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'resolved', -- 'resolved', 'in_progress', 'rejected'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (report_id) REFERENCES reports(id) ON DELETE CASCADE,
    INDEX idx_report (report_id)
);
```

**Fields:**
- `id`: UUID v4
- `report_id`: FK to reports
- `responder_id`: Admin/Staff user_id (nullable)
- `message`: Nội dung phản hồi
- `status`: Trạng thái sau phản hồi

---

### 7. **messages** (Chat messages)

```sql
CREATE TABLE messages (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    content TEXT NOT NULL,
    is_user BOOLEAN DEFAULT TRUE, -- true = user, false = bot
    session_id VARCHAR(36), -- Group messages by session
    metadata JSON, -- Store actions, suggestions, etc.
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_session (user_id, session_id),
    INDEX idx_created_at (created_at)
);
```

**Fields:**
- `id`: UUID v4
- `user_id`: FK to users
- `content`: Nội dung tin nhắn
- `is_user`: true = user message, false = AI response
- `session_id`: Group messages by conversation
- `metadata`: JSON store actions, suggestions, context

---

### 8. **routes** (Tuyến đường)

```sql
CREATE TABLE routes (
    id VARCHAR(36) PRIMARY KEY,
    start_latitude DECIMAL(10, 8) NOT NULL,
    start_longitude DECIMAL(11, 8) NOT NULL,
    end_latitude DECIMAL(10, 8) NOT NULL,
    end_longitude DECIMAL(11, 8) NOT NULL,
    start_address TEXT,
    end_address TEXT,
    strategy VARCHAR(20) NOT NULL, -- 'cleanest', 'fastest', 'balanced'
    avg_aqi INT NOT NULL,
    max_aqi INT NOT NULL,
    distance_km DECIMAL(6, 2) NOT NULL,
    duration_minutes INT NOT NULL,
    coordinates JSON NOT NULL, -- Array of {lat, lng}
    segment_aqis JSON NOT NULL, -- Array of AQI values per segment
    features JSON, -- Array of route features
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_strategy (strategy),
    INDEX idx_location (start_latitude, start_longitude)
);
```

**Fields:**
- `id`: UUID v4
- `start_*`, `end_*`: Start/end coordinates và address
- `strategy`: Chiến lược route
- `avg_aqi`, `max_aqi`: AQI statistics
- `distance_km`, `duration_minutes`: Route metrics
- `coordinates`: JSON array of LatLng
- `segment_aqis`: JSON array of AQI per segment
- `features`: JSON array of features (VD: ["Ưu tiên AQI", "Nhiều cây xanh"])

**Lưu ý:**
- Routes được tính toán real-time từ routing service
- Có thể cache routes phổ biến
- Coordinates lưu dạng JSON array

---

### 9. **user_routes** (Routes đã lưu)

```sql
CREATE TABLE user_routes (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    route_id VARCHAR(36) NOT NULL,
    saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (route_id) REFERENCES routes(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_route (user_id, route_id),
    INDEX idx_user (user_id)
);
```

**Fields:**
- `id`: UUID v4
- `user_id`: FK to users
- `route_id`: FK to routes
- `saved_at`: Thời gian lưu

---

### 10. **recommendations** (Khuyến nghị AI)

```sql
CREATE TABLE recommendations (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    type VARCHAR(50) NOT NULL, -- 'exercise', 'weather', 'air_quality', etc.
    title VARCHAR(255) NOT NULL,
    description TEXT,
    time_range VARCHAR(100), -- "6:00 - 8:00 AM"
    icon VARCHAR(50), -- Icon name
    icon_color VARCHAR(20), -- Hex color
    priority INT DEFAULT 0, -- Higher = more important
    is_read BOOLEAN DEFAULT FALSE,
    expires_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_priority (user_id, priority DESC),
    INDEX idx_user_unread (user_id, is_read)
);
```

**Fields:**
- `id`: UUID v4
- `user_id`: FK to users
- `type`: Loại khuyến nghị
- `title`: Tiêu đề
- `description`: Mô tả chi tiết
- `time_range`: Khung giờ áp dụng
- `icon`, `icon_color`: UI properties
- `priority`: Độ ưu tiên (0-100)
- `is_read`: Đã đọc chưa
- `expires_at`: Hết hạn khi nào

---

### 11. **user_settings** (Cài đặt người dùng)

```sql
CREATE TABLE user_settings (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) UNIQUE NOT NULL,
    aqi_notifications BOOLEAN DEFAULT TRUE,
    auto_location BOOLEAN DEFAULT TRUE,
    reminder_notifications BOOLEAN DEFAULT FALSE,
    favorite_location_lat DECIMAL(10, 8),
    favorite_location_lon DECIMAL(11, 8),
    favorite_location_name VARCHAR(255),
    language VARCHAR(10) DEFAULT 'vi',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Fields:**
- `id`: UUID v4
- `user_id`: FK to users (1:1)
- `aqi_notifications`: Nhận cảnh báo AQI
- `auto_location`: Tự động cập nhật vị trí
- `reminder_notifications`: Nhắc tập thể dục
- `favorite_location_*`: Vị trí ưa thích
- `language`: Ngôn ngữ (vi, en)

---

## 📈 CÁC CHỈ SỐ & METRICS

### 1. **User Metrics (Chỉ số người dùng)**

```sql
-- Tổng số users
SELECT COUNT(*) as total_users FROM users;

-- Users mới trong tháng
SELECT COUNT(*) as new_users_month
FROM users
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 1 MONTH);

-- Active users (đã login trong 30 ngày)
SELECT COUNT(DISTINCT user_id) as active_users
FROM user_sessions
WHERE last_activity >= DATE_SUB(NOW(), INTERVAL 30 DAY);

-- User retention rate
SELECT 
    DATE(created_at) as signup_date,
    COUNT(*) as signups,
    COUNT(CASE WHEN last_activity >= DATE_SUB(NOW(), INTERVAL 7 DAY) THEN 1 END) as active_7d,
    COUNT(CASE WHEN last_activity >= DATE_SUB(NOW(), INTERVAL 30 DAY) THEN 1 END) as active_30d
FROM users
GROUP BY DATE(created_at);
```

**Chỉ số:**
- Total Users
- New Users (daily/weekly/monthly)
- Active Users (DAU/WAU/MAU)
- Retention Rate (7-day, 30-day)
- Churn Rate

---

### 2. **AQI Metrics (Chỉ số chất lượng không khí)**

```sql
-- AQI trung bình theo thành phố
SELECT 
    s.city,
    AVG(r.aqi) as avg_aqi,
    MAX(r.aqi) as max_aqi,
    MIN(r.aqi) as min_aqi,
    COUNT(*) as readings_count
FROM aqi_readings r
JOIN aqi_stations s ON r.station_id = s.id
WHERE r.recorded_at >= DATE_SUB(NOW(), INTERVAL 24 HOUR)
GROUP BY s.city;

-- Xu hướng AQI 7 ngày
SELECT 
    DATE(recorded_at) as date,
    AVG(aqi) as avg_aqi,
    MAX(aqi) as max_aqi
FROM aqi_readings
WHERE recorded_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY DATE(recorded_at)
ORDER BY date;

-- AQI theo giờ trong ngày
SELECT 
    HOUR(recorded_at) as hour,
    AVG(aqi) as avg_aqi
FROM aqi_readings
WHERE recorded_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY HOUR(recorded_at)
ORDER BY hour;

-- Khu vực có AQI cao nhất
SELECT 
    s.name,
    s.address,
    AVG(r.aqi) as avg_aqi,
    MAX(r.aqi) as max_aqi
FROM aqi_readings r
JOIN aqi_stations s ON r.station_id = s.id
WHERE r.recorded_at >= DATE_SUB(NOW(), INTERVAL 24 HOUR)
GROUP BY s.id
ORDER BY avg_aqi DESC
LIMIT 10;
```

**Chỉ số:**
- Average AQI (city/district/hourly)
- Max/Min AQI
- AQI Trend (7-day, 30-day)
- Worst/Best Areas
- AQI Distribution (Good/Moderate/Unhealthy)

---

### 3. **Report Metrics (Chỉ số báo cáo)**

```sql
-- Tổng số reports
SELECT COUNT(*) as total_reports FROM reports;

-- Reports theo status
SELECT 
    status,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM reports), 2) as percentage
FROM reports
GROUP BY status;

-- Reports theo loại ô nhiễm
SELECT 
    type,
    COUNT(*) as count
FROM reports
GROUP BY type
ORDER BY count DESC;

-- Reports theo severity
SELECT 
    severity,
    COUNT(*) as count
FROM reports
GROUP BY severity;

-- Response time (thời gian xử lý)
SELECT 
    AVG(TIMESTAMPDIFF(HOUR, r.created_at, res.created_at)) as avg_response_hours,
    MIN(TIMESTAMPDIFF(HOUR, r.created_at, res.created_at)) as min_response_hours,
    MAX(TIMESTAMPDIFF(HOUR, r.created_at, res.created_at)) as max_response_hours
FROM reports r
JOIN report_responses res ON r.id = res.report_id
WHERE r.status = 'resolved';

-- Reports theo khu vực
SELECT 
    s.district,
    COUNT(*) as report_count
FROM reports r
JOIN aqi_stations s ON (
    ABS(r.latitude - s.latitude) < 0.01 AND
    ABS(r.longitude - s.longitude) < 0.01
)
GROUP BY s.district
ORDER BY report_count DESC;
```

**Chỉ số:**
- Total Reports
- Reports by Status (pending/reviewing/resolved)
- Reports by Type (6 loại ô nhiễm)
- Reports by Severity
- Average Response Time
- Resolution Rate
- Reports by Location (district/city)

---

### 4. **Route Metrics (Chỉ số tuyến đường)**

```sql
-- Routes được sử dụng nhiều nhất
SELECT 
    strategy,
    COUNT(*) as usage_count,
    AVG(avg_aqi) as avg_route_aqi,
    AVG(duration_minutes) as avg_duration
FROM routes
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY strategy;

-- Routes theo AQI range
SELECT 
    CASE 
        WHEN avg_aqi <= 50 THEN 'Good (0-50)'
        WHEN avg_aqi <= 100 THEN 'Moderate (51-100)'
        WHEN avg_aqi <= 150 THEN 'Unhealthy (101-150)'
        ELSE 'Very Unhealthy (150+)'
    END as aqi_range,
    COUNT(*) as route_count
FROM routes
GROUP BY aqi_range;

-- Average route distance/duration
SELECT 
    AVG(distance_km) as avg_distance_km,
    AVG(duration_minutes) as avg_duration_minutes
FROM routes;
```

**Chỉ số:**
- Routes Usage by Strategy
- Average Route AQI
- Average Route Distance/Duration
- Route Distribution by AQI Range

---

### 5. **Chat Metrics (Chỉ số Chat AI)**

```sql
-- Tổng số messages
SELECT COUNT(*) as total_messages FROM messages;

-- Messages theo user
SELECT 
    user_id,
    COUNT(*) as message_count,
    COUNT(CASE WHEN is_user = TRUE THEN 1 END) as user_messages,
    COUNT(CASE WHEN is_user = FALSE THEN 1 END) as bot_messages
FROM messages
GROUP BY user_id
ORDER BY message_count DESC;

-- Average messages per session
SELECT 
    AVG(session_count) as avg_messages_per_session
FROM (
    SELECT session_id, COUNT(*) as session_count
    FROM messages
    GROUP BY session_id
) as sessions;

-- Most common questions
SELECT 
    content,
    COUNT(*) as frequency
FROM messages
WHERE is_user = TRUE
GROUP BY content
ORDER BY frequency DESC
LIMIT 20;
```

**Chỉ số:**
- Total Messages
- Messages per User
- Average Messages per Session
- Most Common Questions
- Bot Response Time

---

### 6. **Recommendation Metrics (Chỉ số khuyến nghị)**

```sql
-- Recommendations theo type
SELECT 
    type,
    COUNT(*) as count,
    COUNT(CASE WHEN is_read = TRUE THEN 1 END) as read_count,
    ROUND(COUNT(CASE WHEN is_read = TRUE THEN 1 END) * 100.0 / COUNT(*), 2) as read_rate
FROM recommendations
GROUP BY type;

-- Unread recommendations
SELECT COUNT(*) as unread_count
FROM recommendations
WHERE is_read = FALSE AND (expires_at IS NULL OR expires_at > NOW());
```

**Chỉ số:**
- Total Recommendations
- Recommendations by Type
- Read Rate
- Unread Count

---

### 7. **System Metrics (Chỉ số hệ thống)**

```sql
-- API Request Count
SELECT 
    DATE(created_at) as date,
    COUNT(*) as request_count,
    COUNT(DISTINCT user_id) as unique_users
FROM api_logs
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 30 DAY)
GROUP BY DATE(created_at);

-- Error Rate
SELECT 
    DATE(created_at) as date,
    COUNT(*) as total_requests,
    COUNT(CASE WHEN status_code >= 400 THEN 1 END) as error_count,
    ROUND(COUNT(CASE WHEN status_code >= 400 THEN 1 END) * 100.0 / COUNT(*), 2) as error_rate
FROM api_logs
GROUP BY DATE(created_at);

-- Average Response Time
SELECT 
    endpoint,
    AVG(response_time_ms) as avg_response_time_ms,
    MAX(response_time_ms) as max_response_time_ms
FROM api_logs
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY endpoint;
```

**Chỉ số:**
- API Request Count (daily/weekly/monthly)
- Error Rate (4xx, 5xx)
- Average Response Time
- Active Endpoints
- Cache Hit Rate

---

## 🔌 API ENDPOINTS SUMMARY

### Authentication
- `POST /api/v1/auth/register` - Đăng ký
- `POST /api/v1/auth/login` - Đăng nhập
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/forgot-password` - Quên mật khẩu
- `POST /api/v1/auth/reset-password` - Reset mật khẩu

### AQI
- `GET /api/v1/aqi/location?lat={lat}&lon={lon}` - Lấy AQI theo location
- `GET /api/v1/aqi/stations` - Danh sách trạm đo
- `GET /api/v1/aqi/trend?days=7` - Xu hướng AQI
- `GET /api/v1/aqi/history?station_id={id}&from={date}&to={date}` - Lịch sử AQI

### Reports
- `POST /api/v1/reports` - Tạo báo cáo
- `GET /api/v1/reports/user?status={status}` - Báo cáo của user
- `GET /api/v1/reports/{id}` - Chi tiết báo cáo
- `PUT /api/v1/reports/{id}` - Cập nhật báo cáo

### Chat
- `POST /api/v1/chat/message` - Gửi tin nhắn
- `GET /api/v1/chat/history?limit={limit}&offset={offset}` - Lịch sử chat
- `DELETE /api/v1/chat/sessions/{id}` - Xóa session

### Routes
- `POST /api/v1/routes/calculate` - Tính toán routes
- `GET /api/v1/routes/user` - Routes đã lưu
- `POST /api/v1/routes/{id}/save` - Lưu route
- `DELETE /api/v1/routes/{id}/save` - Xóa route đã lưu

### Recommendations
- `GET /api/v1/recommendations` - Khuyến nghị cho user
- `PUT /api/v1/recommendations/{id}/read` - Đánh dấu đã đọc

### User
- `GET /api/v1/user/profile` - Profile
- `PUT /api/v1/user/profile` - Cập nhật profile
- `POST /api/v1/user/avatar` - Upload avatar
- `GET /api/v1/user/stats` - Thống kê hoạt động
- `PUT /api/v1/user/settings` - Cập nhật settings

---

## 📊 DASHBOARD METRICS (Tổng hợp)

### Real-time Metrics
1. **Current AQI**: Average AQI across all stations
2. **Active Users**: Users online trong 15 phút
3. **Pending Reports**: Reports chưa xử lý
4. **System Health**: API response time, error rate

### Daily Metrics
1. **New Users**: Số user mới trong ngày
2. **Reports Submitted**: Số báo cáo mới
3. **Reports Resolved**: Số báo cáo đã xử lý
4. **Average AQI**: AQI trung bình trong ngày
5. **Chat Messages**: Tổng số tin nhắn

### Weekly Metrics
1. **User Growth**: Tăng trưởng users
2. **Report Resolution Rate**: Tỷ lệ xử lý báo cáo
3. **AQI Trend**: Xu hướng AQI 7 ngày
4. **Route Usage**: Routes được sử dụng nhiều nhất

### Monthly Metrics
1. **Retention Rate**: Tỷ lệ giữ chân users
2. **Churn Rate**: Tỷ lệ rời bỏ
3. **Top Polluted Areas**: Khu vực ô nhiễm nhất
4. **Most Active Users**: Users tích cực nhất

---

## 🔐 SECURITY & PERFORMANCE

### Indexes Cần Thiết
```sql
-- Users
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);

-- AQI
CREATE INDEX idx_aqi_station_time ON aqi_readings(station_id, recorded_at);
CREATE INDEX idx_aqi_recorded_at ON aqi_readings(recorded_at);

-- Reports
CREATE INDEX idx_reports_user ON reports(user_id);
CREATE INDEX idx_reports_status ON reports(status);
CREATE INDEX idx_reports_location ON reports(latitude, longitude);
CREATE INDEX idx_reports_created_at ON reports(created_at);

-- Messages
CREATE INDEX idx_messages_user_session ON messages(user_id, session_id);
CREATE INDEX idx_messages_created_at ON messages(created_at);
```

### Caching Strategy
- **AQI Data**: Cache 15 phút (Redis)
- **User Profile**: Cache 5 phút
- **Routes**: Cache 1 giờ (same start/end)
- **Recommendations**: Cache 30 phút

### Rate Limiting
- **Authentication**: 5 requests/minute
- **AQI API**: 60 requests/hour per user
- **Chat API**: 30 requests/minute
- **Report API**: 10 reports/day per user

---

**Last Updated:** 2024-01-15  
**Version:** 1.0.0  
**Maintained by:** EcoVision Backend Team

