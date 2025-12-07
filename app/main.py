from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.api.v1.api import api_router
from app.db.database import engine
from app.models import customer, product, order, order_item
from app.middleware import RequestIdMiddleware
from app.exceptions.mcp_exceptions import MCPBaseException, MCPValidationError
from app.schemas.mcp import MCPErrorResponse

# Try to create database tables at startup. If DB is unavailable, skip creation
try:
    customer.Base.metadata.create_all(bind=engine)
    product.Base.metadata.create_all(bind=engine)
    order.Base.metadata.create_all(bind=engine)
    order_item.Base.metadata.create_all(bind=engine)
except Exception as e:
    import logging
    logging.warning("Skipping DB table creation at startup: %s", e)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Add request ID middleware
app.add_middleware(RequestIdMiddleware)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers for MCP errors
@app.exception_handler(MCPValidationError)
async def mcp_validation_error_handler(request: Request, exc: MCPValidationError):
    """Handle MCP validation errors."""
    request_id = getattr(request.state, "request_id", None)
    return JSONResponse(
        status_code=400,
        content=MCPErrorResponse(
            error=exc.error_code,
            message=exc.message,
            request_id=request_id,
            details=exc.details
        ).model_dump(),
        headers={"X-Request-Id": request_id} if request_id else {}
    )


@app.exception_handler(MCPBaseException)
async def mcp_base_error_handler(request: Request, exc: MCPBaseException):
    """Handle general MCP errors."""
    request_id = getattr(request.state, "request_id", None)
    return JSONResponse(
        status_code=500,
        content=MCPErrorResponse(
            error=exc.error_code,
            message=exc.message,
            request_id=request_id,
            details=exc.details
        ).model_dump(),
        headers={"X-Request-Id": request_id} if request_id else {}
    )


# Include API router
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to FastAPI",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
