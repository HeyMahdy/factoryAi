# Factory AI - FastAPI Application

A FastAPI-based factory management system with supplier and product management.

## Features

- **Supplier Management**: Create, read, update, and delete suppliers
- **Product Management**: Manage products with supplier relationships
- **Database Integration**: PostgreSQL with async SQLAlchemy
- **API Documentation**: Automatic OpenAPI/Swagger documentation
- **Database Migrations**: Alembic for database schema management

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy (Async)
- **Migration**: Alembic
- **Package Manager**: Poetry
- **Python**: 3.13+

## Quick Start

### 1. Clone the repository
```bash
git clone <repository-url>
cd factoryAi
```

### 2. Install dependencies
```bash
poetry install
```

### 3. Set up environment variables
Create a `.env` file:
```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost/factory_ai
```

### 4. Run database migrations
```bash
poetry run alembic upgrade head
```

### 5. Start the development server
```bash
poetry run uvicorn factory_ai.main:app --reload
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Suppliers
- `POST /suppliers/` - Create a new supplier
- `GET /suppliers/` - List all suppliers
- `GET /suppliers/{supplier_id}` - Get specific supplier

### Products
- `POST /products/` - Create a new product
- `GET /products/` - List all products
- `GET /products/{product_id}` - Get specific product

## Project Structure

```
factoryAi/
├── factory_ai/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── supplier.py
│   │   └── product.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── supplier.py
│   │   └── product.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── Supplier.py
│   │   └── Product.py
│   └── utils/
│       ├── __init__.py
│       └── table.py
├── alembic/
├── pyproject.toml
└── README.md
```

## Development

### Running Tests
```bash
poetry run pytest
```

### Database Operations
```bash
# Create new migration
poetry run alembic revision --autogenerate -m "Description"

# Apply migrations
poetry run alembic upgrade head

# Downgrade migrations
poetry run alembic downgrade -1
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.