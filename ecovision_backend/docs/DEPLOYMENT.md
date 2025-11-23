# Deployment Guide

Guide for deploying EcoVision Backend to production.

## Prerequisites

- Docker & Docker Compose
- PostgreSQL 15+
- Redis 7+
- Domain name (optional)

## Docker Deployment

1. Build and start services:
```bash
docker-compose up -d
```

2. Run migrations:
```bash
docker-compose exec backend alembic upgrade head
```

3. Seed database (optional):
```bash
docker-compose exec backend python scripts/seed_data.py
```

## Environment Variables

Set all required environment variables in `.env`:

- `DATABASE_URL`
- `SECRET_KEY` (generate strong key)
- `REDIS_URL`
- API keys for external services

## Production Checklist

- [ ] Set `DEBUG=False`
- [ ] Use strong `SECRET_KEY`
- [ ] Configure CORS origins
- [ ] Setup SSL/TLS
- [ ] Configure database backups
- [ ] Setup monitoring
- [ ] Configure logging
- [ ] Setup rate limiting
- [ ] Test all endpoints
- [ ] Run health checks

## Monitoring

- Health check endpoint: `/health`
- Use monitoring tools (Prometheus, Grafana)
- Monitor database performance
- Monitor API response times

## Backup

Regular database backups:
```bash
pg_dump -U ecovision ecovision > backup.sql
```

## Scaling

- Use load balancer for multiple instances
- Scale Redis for caching
- Use connection pooling for database
- Consider read replicas for database

