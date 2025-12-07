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

### Quick Start (Without Database)

The application can run without a MySQL database. The MCP endpoints will work even without a database connection.

1. Activate your virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

2. Start the FastAPI development server:
```bash
# Without auto-reload
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

# With auto-reload (for development)
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The application will be available at:
- API: http://127.0.0.1:8000
- Interactive API docs (Swagger UI): http://127.0.0.1:8000/docs
- Alternative API docs (ReDoc): http://127.0.0.1:8000/redoc
- Root endpoint: http://127.0.0.1:8000/

### With MySQL Database

If you want to use the full CRUD endpoints for Customers, Products, Orders, and Order Items, you'll need a running MySQL server:

1. Ensure MySQL is running and create the database:
```sql
CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Update your `.env` file with your MySQL credentials:
```
DATABASE_URL=mysql+pymysql://your_user:your_password@localhost:3306/fastapi_db
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=your_user
DATABASE_PASSWORD=your_password
DATABASE_NAME=fastapi_db
```

3. Start the server as shown above

## Testing the API

### Test Using Python (Recommended)

Create a test script `test_api.py`:

```python
import urllib.request
import json

# Test health endpoint
try:
    with urllib.request.urlopen('http://127.0.0.1:8000/api/v1/mcp/health') as response:
        data = json.loads(response.read())
        print("✓ Health endpoint status:", response.status)
        print("✓ Health response:", data)
except Exception as e:
    print(f"✗ Error testing health endpoint: {e}")

# Test process endpoint
process_payload = {
    "payload": {
        "items": [
            {"id": "1"},
            {"id": "2", "fail": True}
        ]
    }
}

try:
    req = urllib.request.Request(
        'http://127.0.0.1:8000/api/v1/mcp/process',
        data=json.dumps(process_payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read())
        print("\n✓ Process endpoint status:", response.status)
        print("✓ Process response:")
        print(json.dumps(data, indent=2))
except Exception as e:
    print(f"✗ Error testing process endpoint: {e}")
```

Run the test:
```bash
python test_api.py
```

Expected output:
```
✓ Health endpoint status: 200
✓ Health response: {'status': 'ok'}

✓ Process endpoint status: 200
✓ Process response:
{
  "request_id": "...",
  "processed_count": 2,
  "success_count": 1,
  "failure_count": 1,
  "results": [
    {
      "id": "1",
      "status": "success",
      "message": "Processed successfully",
      "original_data": null
    },
    {
      "id": "2",
      "status": "failed",
      "message": "Processing failed as requested",
      "original_data": null
    }
  ]
}
```

### Test Using cURL

```bash
# Health check
curl -s http://127.0.0.1:8000/api/v1/mcp/health | jq .

# Process items
curl -s -X POST http://127.0.0.1:8000/api/v1/mcp/process \
  -H "Content-Type: application/json" \
  -d '{"payload":{"items":[{"id":"1"},{"id":"2","fail":true}]}}' | jq .

# With custom request ID header
curl -s -X POST http://127.0.0.1:8000/api/v1/mcp/process \
  -H "Content-Type: application/json" \
  -H "X-Request-Id: my-request-123" \
  -d '{"payload":{"items":[{"id":"item-1","data":{"key":"value"}}]}}' | jq .
```

### Test Using Swagger UI

Open http://127.0.0.1:8000/docs in your web browser to access the interactive Swagger UI where you can test all endpoints directly.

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

## MCP Server Integration

This project includes an **MCP stdio bridge** (`mcp_server.py`) that enables integration with Claude Desktop. The bridge automatically starts the FastAPI HTTP server and translates between the MCP stdio protocol and HTTP REST endpoints.

### Quick Integration with Claude Desktop

**Update Claude Desktop config:**

Add to your Claude Desktop configuration file:

**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

**macOS/Linux**: `~/.config/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "fastapi-mcp-server": {
      "command": "D:\\Code\\Github\\PtyhonFastApi\\PythonFastApi\\venv\\Scripts\\python.exe",
      "args": ["D:\\Code\\Github\\PtyhonFastApi\\PythonFastApi\\mcp_server.py"],
      "cwd": "D:\\Code\\Github\\PtyhonFastApi\\PythonFastApi"
    }
  }
}
```

**Important**: Update the `command`, `args`, and `cwd` paths to match your actual installation directory.

**Restart Claude Desktop** - The MCP server will start automatically and provide two tools:
- `mcp_health_check` - Check service health
- `mcp_process_items` - Process batch of items with tracing

### How It Works

1. Claude Desktop launches `mcp_server.py` as a subprocess
2. The bridge script starts the FastAPI HTTP server (uvicorn)
3. MCP requests from Claude are translated to HTTP requests
4. HTTP responses are converted back to MCP responses
5. When Claude Desktop closes, both servers shut down automatically

### Manual Testing (Without Claude Desktop)

You can also start the FastAPI server manually for direct HTTP access:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Then access endpoints directly:
- Health: <http://127.0.0.1:8000/api/v1/mcp/health>
- Process: <http://127.0.0.1:8000/api/v1/mcp/process>

### Available MCP Endpoints

#### Health Check
```
GET /api/v1/mcp/health
```
Returns `{"status": "ok"}` when the service is running.

#### Process Items
```
POST /api/v1/mcp/process
```
Process a batch of items with request tracing.

**Example Request:**
```json
{
  "payload": {
    "items": [
      {"id": "item1"},
      {"id": "item2", "fail": true},
      {"id": "item3", "data": {"key": "value"}}
    ]
  }
}
```

**Example Response:**
```json
{
  "request_id": "uuid-string",
  "processed_count": 3,
  "success_count": 2,
  "failure_count": 1,
  "results": [
    {
      "id": "item1",
      "status": "success",
      "message": "Processed successfully",
      "original_data": null
    },
    {
      "id": "item2",
      "status": "failed",
      "message": "Processing failed as requested",
      "original_data": null
    },
    {
      "id": "item3",
      "status": "success",
      "message": "Processed successfully",
      "original_data": {"key": "value"}
    }
  ]
}
```

### Comprehensive Integration Guide

See **[MCP_INTEGRATION_GUIDE.md](MCP_INTEGRATION_GUIDE.md)** for:
- Detailed setup instructions
- Troubleshooting common issues
- Using with different tools and clients
- Production deployment options
- Architecture overview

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
