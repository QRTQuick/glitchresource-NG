#!/usr/bin/env python3
"""
Simple database creation script without FastAPI dependencies
"""
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import hashlib
import uuid
from datetime import datetime

# Database setup
DATABASE_URL = "sqlite:///./glitchresource.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_password_hash(password: str) -> str:
    """Simple password hashing using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

# Simple models
class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=True)
    google_id = Column(String(255), unique=True, nullable=True)
    role = Column(String(50), default="student")
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Resource(Base):
    __tablename__ = "resources"
    
    id = Column(String, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    tech_tag = Column(String(100), nullable=False)
    category = Column(String(100), nullable=False)
    snippet = Column(Text, nullable=True)
    file_path = Column(String(500), nullable=True)
    download_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Subscription(Base):
    __tablename__ = "subscriptions"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, nullable=False)
    is_active = Column(Boolean, default=False)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, nullable=False)
    amount = Column(Integer, nullable=False)
    currency = Column(String(3), default="NGN")
    paystack_reference = Column(String(255), unique=True, nullable=False)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)

def create_sample_data():
    """Create database tables and sample data"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Create admin user
        admin_user = User(
            id=str(uuid.uuid4()),
            email="admin@glitchresource.ng",
            full_name="Admin User",
            hashed_password=get_password_hash("admin123"),
            role="admin",
            is_active=True,
            is_verified=True
        )
        db.add(admin_user)
        
        # Create sample student user
        student_user = User(
            id=str(uuid.uuid4()),
            email="student@example.com",
            full_name="John Student",
            hashed_password=get_password_hash("student123"),
            role="student",
            is_active=True,
            is_verified=True
        )
        db.add(student_user)
        
        # Create sample resources
        resources = [
            Resource(
                id=str(uuid.uuid4()),
                title="Modern Dashboard UI Template",
                description="A clean, responsive React dashboard with sidebar navigation and data visualization components.",
                tech_tag="React",
                category="UI Resources",
                snippet='const Dashboard = () => {\n  return (\n    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">\n      <div className="bg-white p-6 rounded-lg shadow">\n        <h3>Total Users</h3>\n        <p className="text-2xl font-bold">1,240</p>\n      </div>\n    </div>\n  );\n};',
                is_active=True
            ),
            Resource(
                id=str(uuid.uuid4()),
                title="FastAPI + JWT Authentication",
                description="Standard boilerplate for secure user authentication using FastAPI and OAuth2 with JWT tokens.",
                tech_tag="Python (Flask/FastAPI)",
                category="Backend Resources",
                snippet='from fastapi import FastAPI, Depends\nfrom fastapi.security import HTTPBearer\n\napp = FastAPI()\nsecurity = HTTPBearer()\n\n@app.post("/login")\ndef login(credentials: dict):\n    # Authentication logic\n    return {"access_token": "jwt_token"}',
                is_active=True
            ),
            Resource(
                id=str(uuid.uuid4()),
                title="Android Clean Architecture Starter",
                description="Base project structure for Android using MVVM, Hilt for DI, and Retrofit for networking.",
                tech_tag="Java (Android)",
                category="Mobile Resources",
                snippet='// MainActivity.java\npublic class MainActivity extends AppCompatActivity {\n    @Override\n    protected void onCreate(Bundle savedInstanceState) {\n        super.onCreate(savedInstanceState);\n        setContentView(R.layout.activity_main);\n    }\n}',
                is_active=True
            ),
            Resource(
                id=str(uuid.uuid4()),
                title="PostgreSQL User Schema",
                description="Optimized SQL schema for handling users, profiles, and subscription tracking.",
                tech_tag="Database/SQL",
                category="Backend Resources",
                snippet='CREATE TABLE users (\n    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),\n    email VARCHAR(255) UNIQUE NOT NULL,\n    full_name VARCHAR(255) NOT NULL,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n);\n\nCREATE TABLE subscriptions (\n    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),\n    user_id UUID REFERENCES users(id),\n    is_active BOOLEAN DEFAULT FALSE,\n    start_date TIMESTAMP,\n    end_date TIMESTAMP\n);',
                is_active=True
            ),
            Resource(
                id=str(uuid.uuid4()),
                title="Responsive Landing Page Components",
                description="Collection of Tailwind CSS components for hero sections, features, and pricing tables.",
                tech_tag="UI/UX",
                category="UI Resources",
                snippet='<section class="py-20 bg-gradient-to-r from-blue-600 to-purple-600">\n  <div class="max-w-7xl mx-auto px-4 text-center">\n    <h1 class="text-5xl font-bold text-white mb-6">\n      Build Better Projects\n    </h1>\n    <p class="text-xl text-blue-100 mb-8">\n      Professional templates for Nigerian students\n    </p>\n    <button class="bg-white text-blue-600 px-8 py-3 rounded-lg font-bold">\n      Get Started\n    </button>\n  </div>\n</section>',
                is_active=True
            )
        ]
        
        for resource in resources:
            db.add(resource)
        
        db.commit()
        print("✅ Database and sample data created successfully!")
        print("\n📋 Test Accounts:")
        print("Admin: admin@glitchresource.ng / admin123")
        print("Student: student@example.com / student123")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()