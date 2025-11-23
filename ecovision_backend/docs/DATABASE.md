# Database Schema

Complete database schema documentation for EcoVision Backend.

## Tables

### users
- `id` (PK, UUID)
- `email` (Unique)
- `password_hash`
- `name`
- `phone`
- `avatar_url`
- `email_verified_at`
- `is_active`
- `created_at`
- `updated_at`

### aqi_stations
- `id` (PK, UUID)
- `name`
- `latitude`
- `longitude`
- `address`
- `city`
- `district`
- `is_active`
- `created_at`
- `updated_at`

### aqi_readings
- `id` (PK, UUID)
- `station_id` (FK)
- `aqi`
- `pm25`, `pm10`, `o3`, `no2`, `so2`, `co`
- `temperature`, `humidity`, `pressure`, `wind_speed`
- `recorded_at`
- `created_at`

### reports
- `id` (PK, UUID)
- `user_id` (FK)
- `type`
- `description`
- `latitude`, `longitude`
- `address`
- `severity`
- `status`
- `tracking_code`
- `created_at`
- `updated_at`

### report_images
- `id` (PK, UUID)
- `report_id` (FK)
- `image_url`
- `thumbnail_url`
- `order_index`
- `yolo_detections`
- `created_at`

### routes
- `id` (PK, UUID)
- `start_latitude`, `start_longitude`
- `end_latitude`, `end_longitude`
- `start_address`, `end_address`
- `strategy`
- `avg_aqi`, `max_aqi`
- `distance_km`, `duration_minutes`
- `coordinates` (JSON)
- `segment_aqis` (JSON)
- `features` (JSON)
- `created_at`

### messages
- `id` (PK, UUID)
- `user_id` (FK)
- `content`
- `is_user`
- `session_id`
- `metadata` (JSON)
- `created_at`

### recommendations
- `id` (PK, UUID)
- `user_id` (FK)
- `type`
- `title`
- `description`
- `time_range`
- `icon`, `icon_color`
- `priority`
- `is_read`
- `expires_at`
- `created_at`

### user_settings
- `id` (PK, UUID)
- `user_id` (FK, Unique)
- `aqi_notifications`
- `auto_location`
- `reminder_notifications`
- `favorite_location_lat`, `favorite_location_lon`
- `favorite_location_name`
- `language`
- `created_at`
- `updated_at`

## Relationships

- User 1:N Reports
- User 1:N Messages
- User 1:N Recommendations
- User 1:1 UserSettings
- AQIStation 1:N AQIReading
- Report 1:N ReportImage
- Route 1:N UserRoute

## Indexes

- `users.email` (unique)
- `aqi_readings.station_id, recorded_at`
- `reports.user_id`
- `reports.status`
- `messages.user_id, session_id`

