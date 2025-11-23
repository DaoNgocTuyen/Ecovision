# Module Documentation

Detailed documentation for each module in EcoVision Backend.

## Core Modules

### security.py
JWT token generation and password hashing.

### exceptions.py
Custom exception classes and handlers.

### rate_limiter.py
Rate limiting middleware.

## Feature Modules

### auth
User authentication and authorization.

**Endpoints:**
- Register, Login, Refresh token
- Password reset (TODO)

**Models:**
- User

### aqi
Air Quality Index monitoring.

**Endpoints:**
- Get AQI by location
- Get AQI trend
- List stations

**Models:**
- AQIStation
- AQIReading

### reports
Pollution reporting with YOLOv8 detection.

**Endpoints:**
- Create report
- Get user reports
- Get report details

**Models:**
- Report
- ReportImage
- ReportResponse

**Features:**
- YOLOv8 object detection
- Image compression
- Multiple images per report

### routes
Route calculation with AQI integration.

**Endpoints:**
- Calculate routes
- Save routes
- Get saved routes

**Models:**
- Route
- UserRoute

**Strategies:**
- Cleanest (lowest AQI)
- Fastest (shortest time)
- Balanced (AQI + time)

### chat
AI Chatbot using LangChain.

**Endpoints:**
- Send message
- Get chat history
- Delete session

**Models:**
- Message

**Features:**
- LangChain integration
- Conversation history
- Suggested questions

### recommendations
AI-powered recommendations.

**Endpoints:**
- Get recommendations
- Mark as read

**Models:**
- Recommendation

**Types:**
- Exercise
- Weather
- Health
- Air Quality

### users
User profile and settings management.

**Endpoints:**
- Get/Update profile
- Upload avatar
- Get stats
- Get/Update settings

**Models:**
- UserSetting

### notifications
Push notification service.

**Features:**
- FCM integration
- Notification templates
- Bulk notifications

