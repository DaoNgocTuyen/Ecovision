# API Documentation

Complete API reference for EcoVision Backend.

## Base URL

- Development: `http://localhost:8000`
- Production: `https://api.ecovision.com`

## Authentication

Most endpoints require JWT authentication. Include the token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Endpoints

### Authentication

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `POST /api/v1/auth/refresh` - Refresh access token
- `GET /api/v1/auth/me` - Get current user

### AQI

- `GET /api/v1/aqi/location?lat={lat}&lon={lon}` - Get AQI by location
- `GET /api/v1/aqi/trend?days={days}` - Get AQI trend
- `GET /api/v1/aqi/stations` - Get all stations

### Reports

- `POST /api/v1/reports` - Create pollution report
- `GET /api/v1/reports/user` - Get user reports
- `GET /api/v1/reports/{id}` - Get report by ID

### Routes

- `POST /api/v1/routes/calculate` - Calculate routes
- `GET /api/v1/routes/user` - Get saved routes
- `POST /api/v1/routes/{id}/save` - Save route
- `DELETE /api/v1/routes/{id}/save` - Delete saved route

### Chat

- `POST /api/v1/chat/message` - Send message
- `GET /api/v1/chat/history` - Get chat history
- `DELETE /api/v1/chat/sessions/{id}` - Delete session

### Recommendations

- `GET /api/v1/recommendations` - Get recommendations
- `PUT /api/v1/recommendations/{id}/read` - Mark as read

### Users

- `GET /api/v1/user/profile` - Get profile
- `PUT /api/v1/user/profile` - Update profile
- `POST /api/v1/user/avatar` - Upload avatar
- `GET /api/v1/user/stats` - Get user stats
- `GET /api/v1/user/settings` - Get settings
- `PUT /api/v1/user/settings` - Update settings

## Response Format

### Success Response
```json
{
  "success": true,
  "message": "Success message",
  "data": {...}
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "message": "Error message",
    "code": "ErrorCode"
  }
}
```

## Rate Limiting

- 60 requests per minute per IP
- 1000 requests per hour per IP

## Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `422` - Validation Error
- `429` - Rate Limit Exceeded
- `500` - Internal Server Error

