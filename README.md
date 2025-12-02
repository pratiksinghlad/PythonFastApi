# FastAPI MySQL Project

A FastAPI application with SQLAlchemy ORM and MySQL database backend.

## Features

- FastAPI framework for building APIs
- SQLAlchemy ORM for database operations
- MySQL database support
- RESTful API endpoints for:
  - Customers
  - Products
  - Orders
  - Order Items
- Automatic API documentation (Swagger UI)
- Environment-based configuration
- Standard project structure

## Project Structure

```
PtyhonFastApi/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── api.py          # API router
│   │       └── endpoints/      # API endpoints
│   │           ├── __init__.py
│   │           ├── customers.py
│   │           ├── products.py
│   │           ├── orders.py
│   │           └── order_items.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py           # Application configuration
│   ├── crud/                   # CRUD operations
│   │   ├── __init__.py
│   │   ├── customer.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── order_item.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py         # Database connection
│   ├── models/                 # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── customer.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── order_item.py
│   └── schemas/                # Pydantic schemas
│       ├── __init__.py
│       ├── customer.py
│       ├── product.py
│       ├── order.py
│       └── order_item.py
├── .env.example                # Example environment variables
├── .gitignore
├── requirements.txt            # Python dependencies
└── README.md
```

## Setup

### Prerequisites

- Python 3.8+
- MySQL 5.7+ or MySQL 8.0+
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
cd d:\Code\Github\PtyhonFastApi
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Configure environment variables:
```bash
# Copy the example env file
copy .env.example .env

# Edit .env with your database credentials
```

6. Update the `.env` file with your MySQL database credentials:
```
DATABASE_URL=mysql+pymysql://your_user:your_password@localhost:3306/fastapi_db
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=your_user
DATABASE_PASSWORD=your_password
DATABASE_NAME=fastapi_db
```

7. Create the database:
```sql
CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## Running the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The application will be available at:
- API: http://localhost:8000
- Interactive API docs (Swagger UI): http://localhost:8000/docs
- Alternative API docs (ReDoc): http://localhost:8000/redoc

## API Endpoints

### Customers
- `GET /api/v1/customers/` - Get all customers
- `GET /api/v1/customers/{customer_id}` - Get customer by ID
- `GET /api/v1/customers/city/{city}` - Get customers by city
- `POST /api/v1/customers/` - Create a new customer
- `PUT /api/v1/customers/{customer_id}` - Update a customer
- `DELETE /api/v1/customers/{customer_id}` - Delete a customer

### Products
- `GET /api/v1/products/` - Get all products
- `GET /api/v1/products/{product_id}` - Get product by ID
- `POST /api/v1/products/` - Create a new product
- `PUT /api/v1/products/{product_id}` - Update a product
- `DELETE /api/v1/products/{product_id}` - Delete a product

### Orders
- `GET /api/v1/orders/` - Get all orders
- `GET /api/v1/orders/{order_id}` - Get order by ID
- `GET /api/v1/orders/customer/{customer_id}` - Get orders by customer
- `POST /api/v1/orders/` - Create a new order
- `PUT /api/v1/orders/{order_id}` - Update an order
- `DELETE /api/v1/orders/{order_id}` - Delete an order

### Order Items
- `GET /api/v1/order-items/` - Get all order items
- `GET /api/v1/order-items/{order_item_id}` - Get order item by ID
- `GET /api/v1/order-items/order/{order_id}` - Get order items by order
- `POST /api/v1/order-items/` - Create a new order item
- `PUT /api/v1/order-items/{order_item_id}` - Update an order item
- `DELETE /api/v1/order-items/{order_item_id}` - Delete an order item

### MCP (Message/Model/Processing)
- `GET /api/v1/mcp/health` - Health check endpoint, returns `{"status": "ok"}`
- `POST /api/v1/mcp/process` - Process a batch of items and return structured results

## MCP Server API

The MCP (Message/Model/Processing) server exposes functionality for batch processing of items with request tracing support.

### Features

- **Batch Processing**: Process multiple items in a single request
- **Request Tracing**: Supports `X-Request-Id` header for request correlation
- **Pluggable Storage**: Uses an in-memory repository by default (can be swapped for persistent storage)
- **Structured Responses**: Returns detailed processing results for each item

### Usage Examples

#### Health Check

```bash
curl -s http://localhost:8000/api/v1/mcp/health | jq
```

Response:
```json
{
  "status": "ok"
}
```

#### Process Items

```bash
curl -s -X POST http://localhost:8000/api/v1/mcp/process \
  -H "Content-Type: application/json" \
  -d '{"payload":{"items":[{"id":"1"},{"id":"2","fail":true}]}}' | jq
```

Response:
```json
{
  "request_id": "abc-123",
  "processed_count": 2,
  "success_count": 1,
  "failure_count": 1,
  "results": [
    {"id": "1", "status": "success", "message": "Processed successfully"},
    {"id": "2", "status": "failed", "message": "Processing failed as requested"}
  ]
}
```

#### With Custom Request ID

```bash
curl -s -X POST http://localhost:8000/api/v1/mcp/process \
  -H "Content-Type: application/json" \
  -H "X-Request-Id: my-custom-request-123" \
  -d '{"payload":{"items":[{"id":"item-1","data":{"key":"value"}}]}}' | jq
```

## Docker

### Build and Run

```bash
# Build Docker image
docker build -t mcp-fastapi:latest .

# Run Docker container
docker run --rm -p 8000:8000 mcp-fastapi:latest
```

## Testing

Run tests using pytest:

```bash
pytest tests/ -v
```

## Database Schema

The project includes the following tables:

- **Customers**: Customer information (Id, Name, City)
- **Products**: Product catalog (Id, Name, Price)
- **Orders**: Customer orders (Id, OrderDate, CustomerId)
- **OrderItems**: Items in each order (Id, ProductName, Price, OrderId)

All tables include `CreatedAt` and `UpdatedAt` timestamp fields for audit purposes.

## Development

### Adding New Features

1. Create a new model in `app/models/`
2. Create corresponding schemas in `app/schemas/`
3. Create CRUD operations in `app/crud/`
4. Create API endpoints in `app/api/v1/endpoints/`
5. Register the router in `app/api/v1/api.py`

### Database Migrations

For production use, consider using Alembic for database migrations:

```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation using Python type annotations
- **PyMySQL**: Pure Python MySQL client
- **Uvicorn**: Lightning-fast ASGI server
- **MySQL**: Relational database management system

## License

This project is open source and available under the MIT License.
