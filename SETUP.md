# 🚀 Setup Guide

## ✅ Installation Complete!

All Python packages have been successfully installed.

## 📝 Next Steps

### 1. Configure Database (`.env` file)

Edit the `.env` file with your MySQL credentials:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/fastapi_db
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=YOUR_PASSWORD
DATABASE_NAME=fastapi_db
```

### 2. Create MySQL Database

Connect to your MySQL server and run:

```sql
CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Or using command line:

```cmd
mysql -u root -p -e "CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### 3. Run the Application

**Option A - Using run.py:**
```cmd
python run.py
```

**Option B - Using uvicorn directly:**
```cmd
uvicorn app.main:app --reload
```

**Option C - Using uvicorn with custom host/port:**
```cmd
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Access the Application

Once running, access:

- 🌐 **API Base URL**: http://localhost:8000
- 📚 **Swagger UI (Interactive Docs)**: http://localhost:8000/docs
- 📖 **ReDoc (Alternative Docs)**: http://localhost:8000/redoc
- ❤️ **Health Check**: http://localhost:8000/health

## 🧪 Test the API

### Using Swagger UI (Recommended for beginners)
1. Go to http://localhost:8000/docs
2. Click on any endpoint
3. Click "Try it out"
4. Fill in the parameters
5. Click "Execute"

### Using curl

**Create a customer:**
```cmd
curl -X POST "http://localhost:8000/api/v1/customers/" ^
  -H "Content-Type: application/json" ^
  -d "{\"Name\": \"John Doe\", \"City\": \"New York\"}"
```

**Get all customers:**
```cmd
curl http://localhost:8000/api/v1/customers/
```

**Create a product:**
```cmd
curl -X POST "http://localhost:8000/api/v1/products/" ^
  -H "Content-Type: application/json" ^
  -d "{\"Name\": \"Laptop\", \"Price\": 999.99}"
```

**Get all products:**
```cmd
curl http://localhost:8000/api/v1/products/
```

## 📊 Database Tables Created

When you first run the application, the following tables will be automatically created:

- ✅ **Customers** (Id, Name, City, CreatedAt, UpdatedAt)
- ✅ **Products** (Id, Name, Price, CreatedAt, UpdatedAt)
- ✅ **Orders** (Id, OrderDate, CustomerId, CreatedAt, UpdatedAt)
- ✅ **OrderItems** (Id, ProductName, Price, OrderId, CreatedAt, UpdatedAt)

## 🔧 Troubleshooting

### Database Connection Error
- Make sure MySQL server is running
- Verify credentials in `.env` file
- Ensure the database `fastapi_db` exists

### Port Already in Use
```cmd
# Use a different port
uvicorn app.main:app --reload --port 8001
```

### Import Errors in VS Code
- Make sure you've selected the virtual environment in VS Code
- Press `Ctrl+Shift+P` → "Python: Select Interpreter" → Choose `venv`

## 📚 API Endpoints Reference

### Customers
- `GET /api/v1/customers/` - List all customers
- `GET /api/v1/customers/{id}` - Get customer with orders
- `GET /api/v1/customers/city/{city}` - Get customers by city
- `POST /api/v1/customers/` - Create customer
- `PUT /api/v1/customers/{id}` - Update customer
- `DELETE /api/v1/customers/{id}` - Delete customer

### Products
- `GET /api/v1/products/` - List all products
- `GET /api/v1/products/{id}` - Get product
- `POST /api/v1/products/` - Create product
- `PUT /api/v1/products/{id}` - Update product
- `DELETE /api/v1/products/{id}` - Delete product

### Orders
- `GET /api/v1/orders/` - List all orders
- `GET /api/v1/orders/{id}` - Get order with items
- `GET /api/v1/orders/customer/{customer_id}` - Get orders by customer
- `POST /api/v1/orders/` - Create order
- `PUT /api/v1/orders/{id}` - Update order
- `DELETE /api/v1/orders/{id}` - Delete order

### Order Items
- `GET /api/v1/order-items/` - List all order items
- `GET /api/v1/order-items/{id}` - Get order item
- `GET /api/v1/order-items/order/{order_id}` - Get items by order
- `POST /api/v1/order-items/` - Create order item
- `PUT /api/v1/order-items/{id}` - Update order item
- `DELETE /api/v1/order-items/{id}` - Delete order item

## 🎉 You're Ready!

Your FastAPI application is ready to use. Start the server and begin building!
