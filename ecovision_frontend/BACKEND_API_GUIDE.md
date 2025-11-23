# 📡 HƯỚNG DẪN BACKEND API - ECOVISION

> Tài liệu chi tiết cho Backend Developer để hiểu cách Mobile App tích hợp API và yêu cầu Backend cần cung cấp

---

## 📋 MỤC LỤC

1. [Tổng Quan](#tổng-quan)
2. [Kiến Trúc Hiện Tại](#kiến-trúc-hiện-tại)
3. [API Endpoints Cần Thiết](#api-endpoints-cần-thiết)
4. [Data Models](#data-models)
5. [Authentication](#authentication)
6. [Caching Strategy](#caching-strategy)
7. [Error Handling](#error-handling)
8. [Testing](#testing)

---

## 🎯 TỔNG QUAN

### App Hiện Tại
EcoVision Mobile App hiện đang sử dụng:
- **AQICN API** (bên thứ 3) cho dữ liệu chất lượng không khí
- **Mock data** cho các features khác (Chat AI, Report, Profile)

### Mục Tiêu Backend
Backend cần cung cấp API để thay thế mock data và tích hợp với các dịch vụ thực tế.

---

## 🏗️ KIẾN TRÚC HIỆN TẠI

### Clean Architecture Pattern

```
lib/features/[feature_name]/
├── data/
│   ├── models/          # Data models (JSON serialization)
│   ├── services/        # API services (HTTP calls)
│   └── repositories/    # Business logic + caching
├── domain/
│   └── models/          # Domain models (UI models)
└── presentation/
    ├── pages/           # Screens
    ├── widgets/         # UI components
    └── providers/       # State management (Riverpod)
```

### Data Flow

```
UI (Widget)
    ↓
Provider (Riverpod)
    ↓
Repository (Business Logic + Cache)
    ↓
Service (HTTP Client)
    ↓
API Backend
```

---

## 🔌 API ENDPOINTS CẦN THIẾT

### 1. AQI (Air Quality Index) API

**Hiện tại:** Đang dùng AQICN API (bên thứ 3)

**Backend cần cung cấp:**

#### `GET /api/v1/aqi/location`
Lấy chỉ số AQI theo GPS coordinates

**Request:**
```http
GET /api/v1/aqi/location?lat=16.0544&lon=108.2022
Authorization: Bearer {token}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "aqi": 67,
    "location": {
      "latitude": 16.0544,
      "longitude": 108.2022,
      "address": "Đường Hoàng Sa, Quận Sơn Trà, Đà Nẵng",
      "city": "Đà Nẵng"
    },
    "pollutants": {
      "pm25": 45.2,
      "pm10": 62.8,
      "o3": 28.5,
      "no2": 15.3,
      "so2": 8.1,
      "co": 0.4
    },
    "weather": {
      "temperature": 28.5,
      "humidity": 75,
      "pressure": 1013,
      "windSpeed": 12.5
    },
    "status": "Trung bình",
    "color": "#FFC107",
    "advice": "Chấp nhận được cho hầu hết mọi người",
    "timestamp": "2024-01-15T10:30:00Z",
    "source": "Vietnam Environment Administration"
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "LOCATION_NOT_FOUND",
    "message": "Không tìm thấy dữ liệu AQI cho vị trí này",
    "details": "No monitoring station within 50km radius"
  }
}
```

---

### 2. Chat AI API

**Hiện tại:** Mock responses

**Backend cần cung cấp:**

#### `POST /api/v1/chat/message`
Gửi tin nhắn và nhận phản hồi từ AI

**Request:**
```http
POST /api/v1/chat/message
Authorization: Bearer {token}
Content-Type: application/json

{
  "message": "Chất lượng không khí hôm nay thế nào?",
  "context": {
    "userId": "user123",
    "location": {
      "latitude": 16.0544,
      "longitude": 108.2022
    },
    "currentAqi": 67
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "messageId": "msg_abc123",
    "response": "Chất lượng không khí hôm nay ở mức trung bình với AQI 67. Bạn có thể hoạt động bình thường nhưng nên hạn chế vận động mạnh ngoài trời.",
    "suggestions": [
      "Xem chi tiết AQI",
      "Lời khuyên sức khỏe",
      "Dự báo 7 ngày"
    ],
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

#### `GET /api/v1/chat/history`
Lấy lịch sử chat

**Request:**
```http
GET /api/v1/chat/history?limit=50&offset=0
Authorization: Bearer {token}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "messages": [
      {
        "id": "msg_abc123",
        "type": "user",
        "content": "Chất lượng không khí hôm nay thế nào?",
        "timestamp": "2024-01-15T10:30:00Z"
      },
      {
        "id": "msg_abc124",
        "type": "ai",
        "content": "Chất lượng không khí hôm nay ở mức trung bình...",
        "timestamp": "2024-01-15T10:30:05Z"
      }
    ],
    "pagination": {
      "total": 150,
      "limit": 50,
      "offset": 0,
      "hasMore": true
    }
  }
}
```

---

### 3. Report (Báo Cáo Ô Nhiễm) API

**Hiện tại:** Mock data

**Backend cần cung cấp:**

#### `POST /api/v1/reports`
Tạo báo cáo ô nhiễm mới

**Request:**
```http
POST /api/v1/reports
Authorization: Bearer {token}
Content-Type: multipart/form-data

{
  "type": "air_pollution",
  "description": "Khói bụi từ nhà máy",
  "location": {
    "latitude": 16.0544,
    "longitude": 108.2022,
    "address": "123 Đường ABC, Quận XYZ"
  },
  "severity": "high",
  "images": [File, File],
  "timestamp": "2024-01-15T10:30:00Z"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "reportId": "rpt_abc123",
    "status": "pending",
    "message": "Báo cáo đã được gửi thành công",
    "estimatedResponseTime": "24 hours",
    "trackingCode": "ECO-2024-001234"
  }
}
```

#### `GET /api/v1/reports/user`
Lấy danh sách báo cáo của user

**Request:**
```http
GET /api/v1/reports/user?status=all&limit=20&offset=0
Authorization: Bearer {token}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "reports": [
      {
        "id": "rpt_abc123",
        "type": "air_pollution",
        "description": "Khói bụi từ nhà máy",
        "location": {
          "address": "123 Đường ABC, Quận XYZ"
        },
        "status": "resolved",
        "severity": "high",
        "images": [
          "https://cdn.ecovision.com/reports/img1.jpg"
        ],
        "createdAt": "2024-01-15T10:30:00Z",
        "updatedAt": "2024-01-16T14:20:00Z",
        "response": {
          "message": "Đã xử lý xong",
          "respondedBy": "Sở Tài Nguyên Môi Trường",
          "respondedAt": "2024-01-16T14:20:00Z"
        }
      }
    ],
    "pagination": {
      "total": 15,
      "limit": 20,
      "offset": 0
    }
  }
}
```

---

### 4. User Profile API

**Hiện tại:** Mock data

**Backend cần cung cấp:**

#### `GET /api/v1/user/profile`
Lấy thông tin profile

**Request:**
```http
GET /api/v1/user/profile
Authorization: Bearer {token}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "user123",
    "name": "Nguyễn Văn A",
    "email": "nguyenvana@example.com",
    "phone": "+84901234567",
    "avatar": "https://cdn.ecovision.com/avatars/user123.jpg",
    "stats": {
      "reportsSubmitted": 12,
      "reportsResolved": 8,
      "pointsEarned": 450,
      "rank": "Gold"
    },
    "settings": {
      "notifications": true,
      "locationTracking": true,
      "language": "vi"
    },
    "createdAt": "2023-06-15T08:00:00Z"
  }
}
```

#### `PUT /api/v1/user/profile`
Cập nhật profile

**Request:**
```http
PUT /api/v1/user/profile
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Nguyễn Văn B",
  "phone": "+84901234568",
  "settings": {
    "notifications": false
  }
}
```

#### `POST /api/v1/user/avatar`
Upload avatar

**Request:**
```http
POST /api/v1/user/avatar
Authorization: Bearer {token}
Content-Type: multipart/form-data

{
  "avatar": File
}
```

---

### 5. Authentication API

#### `POST /api/v1/auth/register`
Đăng ký tài khoản

**Request:**
```json
{
  "name": "Nguyễn Văn A",
  "email": "nguyenvana@example.com",
  "password": "SecurePass123!",
  "phone": "+84901234567"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "userId": "user123",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 3600
  }
}
```

#### `POST /api/v1/auth/login`
Đăng nhập

**Request:**
```json
{
  "email": "nguyenvana@example.com",
  "password": "SecurePass123!"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "userId": "user123",
    "accessToken": "eyJhbGciOiJIUzI1NiIs...",
    "refreshToken": "eyJhbGciOiJIUzI1NiIs...",
    "expiresIn": 3600,
    "user": {
      "name": "Nguyễn Văn A",
      "email": "nguyenvana@example.com",
      "avatar": "https://cdn.ecovision.com/avatars/user123.jpg"
    }
  }
}
```

#### `POST /api/v1/auth/refresh`
Refresh token

**Request:**
```json
{
  "refreshToken": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

## 📊 DATA MODELS

### AQI Data Model (Mobile)

```dart
class AQIData {
  final int aqi;
  final String cityName;
  final double pm25;
  final double pm10;
  final double o3;
  final double temperature;
  final double humidity;
  final DateTime updateTime;
  final String attribution;
  
  // Computed properties
  String get status; // "Tốt", "Trung bình", "Kém", etc.
  Color get color;   // Green, Yellow, Orange, Red
  String get advice; // Health advice
}
```

### Message Model (Mobile)

```dart
class MessageModel {
  final String id;
  final String content;
  final bool isUser;
  final DateTime timestamp;
  final List<String>? suggestions;
}
```

### Report Model (Mobile)

```dart
class ReportModel {
  final String id;
  final String type;
  final String description;
  final LocationData location;
  final String severity;
  final List<String> imageUrls;
  final String status;
  final DateTime createdAt;
  final ResponseData? response;
}
```

---

## 🔐 AUTHENTICATION

### Token-Based Authentication

Mobile app sử dụng **JWT Bearer Token**:

```dart
// HTTP Headers
headers: {
  'Authorization': 'Bearer ${accessToken}',
  'Content-Type': 'application/json',
  'Accept': 'application/json',
}
```

### Token Storage

- **Access Token**: Lưu trong memory (không persist)
- **Refresh Token**: Lưu trong secure storage (encrypted)

### Token Refresh Flow

```
1. API call fails with 401 Unauthorized
2. App automatically calls /auth/refresh
3. Get new access token
4. Retry original API call
5. If refresh fails → Logout user
```

---

## 💾 CACHING STRATEGY

### Mobile App Caching

App sử dụng **SharedPreferences** để cache:

```dart
// Cache duration
const int CACHE_MINUTES = 15;

// Cache key format
String cacheKey = 'aqi_cache';
String timestampKey = 'aqi_timestamp';

// Cache logic
if (cacheAge < 15 minutes) {
  return cachedData;
} else {
  fetchFromAPI();
}
```

### Backend Recommendations

1. **Response Headers:**
```http
Cache-Control: public, max-age=900
ETag: "abc123"
Last-Modified: Mon, 15 Jan 2024 10:30:00 GMT
```

2. **Conditional Requests:**
```http
If-None-Match: "abc123"
If-Modified-Since: Mon, 15 Jan 2024 10:30:00 GMT
```

3. **304 Not Modified Response:**
```http
HTTP/1.1 304 Not Modified
Cache-Control: public, max-age=900
```

---

## ⚠️ ERROR HANDLING

### Standard Error Response

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable message",
    "details": "Additional details for debugging",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

### Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `UNAUTHORIZED` | 401 | Token invalid/expired |
| `FORBIDDEN` | 403 | No permission |
| `NOT_FOUND` | 404 | Resource not found |
| `VALIDATION_ERROR` | 422 | Invalid input data |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `SERVER_ERROR` | 500 | Internal server error |
| `SERVICE_UNAVAILABLE` | 503 | Service temporarily down |

### Mobile Error Handling

```dart
try {
  final response = await apiService.fetchData();
  return response.data;
} catch (e) {
  if (e is UnauthorizedException) {
    // Refresh token or logout
  } else if (e is NetworkException) {
    // Show offline message
  } else {
    // Show generic error
  }
  
  // Fallback to cache
  return cachedData;
}
```

---

## 🧪 TESTING

### API Testing Checklist

- [ ] **Authentication**
  - [ ] Login with valid credentials
  - [ ] Login with invalid credentials
  - [ ] Token refresh
  - [ ] Token expiration handling

- [ ] **AQI API**
  - [ ] Get AQI by valid location
  - [ ] Get AQI by invalid location
  - [ ] Response time < 2 seconds
  - [ ] Cache headers present

- [ ] **Chat API**
  - [ ] Send message and receive response
  - [ ] Handle long messages
  - [ ] Get chat history
  - [ ] Pagination works

- [ ] **Report API**
  - [ ] Create report with images
  - [ ] Create report without images
  - [ ] Get user reports
  - [ ] Filter by status

- [ ] **Error Handling**
  - [ ] 401 Unauthorized
  - [ ] 404 Not Found
  - [ ] 500 Server Error
  - [ ] Network timeout

### Sample API Test (Postman/cURL)

```bash
# Login
curl -X POST https://api.ecovision.com/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123!"
  }'

# Get AQI
curl -X GET "https://api.ecovision.com/v1/aqi/location?lat=16.0544&lon=108.2022" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Create Report
curl -X POST https://api.ecovision.com/v1/reports \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "type=air_pollution" \
  -F "description=Test report" \
  -F "latitude=16.0544" \
  -F "longitude=108.2022" \
  -F "images=@photo1.jpg"
```

---

## 📝 IMPLEMENTATION NOTES

### 1. Rate Limiting

Backend nên implement rate limiting:
- **Authentication**: 5 requests/minute
- **AQI API**: 60 requests/hour per user
- **Chat API**: 30 requests/minute
- **Report API**: 10 reports/day per user

### 2. Image Upload

- **Max file size**: 5MB per image
- **Max images**: 5 per report
- **Formats**: JPEG, PNG
- **Compression**: Backend should compress to max 1MB
- **Storage**: CDN for fast delivery

### 3. Pagination

Standard pagination format:
```json
{
  "data": [...],
  "pagination": {
    "total": 150,
    "limit": 20,
    "offset": 0,
    "hasMore": true
  }
}
```

### 4. Localization

Support multiple languages via header:
```http
Accept-Language: vi-VN
```

Response messages should be in requested language.

### 5. Monitoring

Backend should log:
- API response times
- Error rates
- User activity
- Cache hit rates

---

## 🚀 DEPLOYMENT

### Base URLs

- **Development**: `https://dev-api.ecovision.com`
- **Staging**: `https://staging-api.ecovision.com`
- **Production**: `https://api.ecovision.com`

### API Versioning

Use URL versioning: `/api/v1/`, `/api/v2/`

### Health Check

```http
GET /health

Response:
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

## 📞 CONTACT

**Mobile Team:**
- Email: mobile-dev@ecovision.com
- Slack: #mobile-team

**Backend Team:**
- Email: backend-dev@ecovision.com
- Slack: #backend-team

**API Documentation:**
- Swagger: https://api.ecovision.com/docs
- Postman Collection: [Link]

---

## 📚 REFERENCES

- [AQICN API Documentation](https://aqicn.org/api/)
- [Flutter HTTP Package](https://pub.dev/packages/http)
- [Riverpod State Management](https://riverpod.dev/)
- [Clean Architecture in Flutter](https://resocoder.com/flutter-clean-architecture/)

---

**Last Updated:** 2024-01-15  
**Version:** 1.0.0  
**Maintained by:** EcoVision Mobile Team
