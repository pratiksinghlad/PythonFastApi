"""
Pytest configuration and fixtures.
"""
import os
import sys

# Set environment variables BEFORE any imports
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
os.environ["DATABASE_HOST"] = "localhost"
os.environ["DATABASE_PORT"] = "3306"
os.environ["DATABASE_USER"] = "test"
os.environ["DATABASE_PASSWORD"] = "test"
os.environ["DATABASE_NAME"] = "test_db"

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Now we can import app modules
from app.db.database import Base, get_db


# Create a test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database session for testing."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    """Create and tear down test database."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
    # Cleanup test database file
    if os.path.exists("./test.db"):
        os.remove("./test.db")


@pytest.fixture(scope="module")
def test_app():
    """Create test application with test database."""
    from app.main import app
    
    # Override the database dependency
    app.dependency_overrides[get_db] = override_get_db
    
    yield app
    
    # Cleanup
    app.dependency_overrides.clear()
