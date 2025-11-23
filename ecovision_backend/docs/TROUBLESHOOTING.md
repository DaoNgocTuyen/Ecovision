# Troubleshooting Guide

Common issues and solutions.

## Database Issues

### Connection refused
- Check PostgreSQL is running
- Verify DATABASE_URL
- Check firewall settings

### Migration errors
- Check database schema
- Verify Alembic version
- Try manual migration

## Redis Issues

### Connection failed
- Check Redis is running
- Verify REDIS_URL
- Check network connectivity

## API Issues

### 401 Unauthorized
- Check token is valid
- Verify token expiration
- Check Authorization header format

### 429 Rate Limit
- Wait before retrying
- Check rate limit settings
- Consider increasing limits

## YOLOv8 Issues

### Model not found
- Place model file in `models/`
- Check YOLO_MODEL_PATH in config
- Verify model file exists

### Detection errors
- Check image format
- Verify model is compatible
- Check GPU/CUDA if using

## Import Errors

### Module not found
- Activate virtual environment
- Install dependencies
- Check PYTHONPATH

## Performance Issues

### Slow queries
- Add database indexes
- Check query optimization
- Consider caching

### High memory usage
- Check for memory leaks
- Optimize image processing
- Reduce batch sizes

## Getting Help

- Check logs in `logs/`
- Review error messages
- Check GitHub issues
- Contact development team

