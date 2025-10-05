"""
Quick test script to verify FastAPI setup
"""
import sys
try:
    import fastapi
    import uvicorn
    import sqlalchemy
    import pymysql
    import pydantic
    from app.core.config import settings
    
    print("✅ All imports successful!")
    print(f"\n📦 Installed versions:")
    print(f"  - FastAPI: {fastapi.__version__}")
    print(f"  - Uvicorn: {uvicorn.__version__}")
    print(f"  - SQLAlchemy: {sqlalchemy.__version__}")
    print(f"  - PyMySQL: {pymysql.__version__}")
    print(f"  - Pydantic: {pydantic.__version__}")
    
    print(f"\n⚙️ Configuration:")
    print(f"  - App Name: {settings.APP_NAME}")
    print(f"  - App Version: {settings.APP_VERSION}")
    print(f"  - Debug Mode: {settings.DEBUG}")
    print(f"  - Database: {settings.DATABASE_NAME}")
    print(f"  - Database Host: {settings.DATABASE_HOST}:{settings.DATABASE_PORT}")
    
    print(f"\n🎉 Setup verification complete!")
    print(f"\n📝 Next steps:")
    print(f"  1. Make sure MySQL is running")
    print(f"  2. Create database: CREATE DATABASE {settings.DATABASE_NAME};")
    print(f"  3. Run: python run.py")
    print(f"  4. Visit: http://localhost:8000/docs")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
