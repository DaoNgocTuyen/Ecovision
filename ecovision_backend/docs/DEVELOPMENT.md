# Development Guide

Guide for developers working on EcoVision Backend.

## Setup Development Environment

1. Clone repository
2. Create virtual environment
3. Install dependencies:
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

4. Setup pre-commit hooks (optional):
```bash
pre-commit install
```

## Code Style

- Use Black for formatting
- Follow PEP 8
- Type hints required
- Docstrings for all functions

## Running Tests

```bash
pytest
pytest --cov=app  # With coverage
```

## Database Migrations

Create migration:
```bash
alembic revision --autogenerate -m "Description"
```

Apply migration:
```bash
alembic upgrade head
```

Rollback:
```bash
alembic downgrade -1
```

## Adding New Features

1. Create module in `app/`
2. Add models, schemas, routes, service
3. Register router in `app/main.py`
4. Create migration if needed
5. Write tests
6. Update documentation

## Debugging

Enable debug mode in `.env`:
```
DEBUG=True
```

Use FastAPI's interactive docs at `/docs` for testing endpoints.

## Common Issues

### Database connection errors
- Check DATABASE_URL in .env
- Ensure PostgreSQL is running
- Check database exists

### Import errors
- Ensure virtual environment is activated
- Check PYTHONPATH
- Verify all dependencies installed

