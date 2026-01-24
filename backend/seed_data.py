from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, User, Resource, TechTag, ResourceCategory, UserRole
from utils.auth import get_password_hash
import uuid

def create_sample_data():
    """Create sample data for development"""
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Create admin user
        admin_user = User(
            id=uuid.uuid4(),
            email="admin@glitchresource.ng",
            full_name="Admin User",
            hashed_password=get_password_hash("admin123"),
            role=UserRole.ADMIN,
            is_active=True,
            is_verified=True
        )
        db.add(admin_user)
        
        # Create sample student user
        student_user = User(
            id=uuid.uuid4(),
            email="student@example.com",
            full_name="John Student",
            hashed_password=get_password_hash("student123"),
            role=UserRole.STUDENT,
            is_active=True,
            is_verified=True
        )
        db.add(student_user)
        
        # Create sample resources
        resources = [
            Resource(
                id=uuid.uuid4(),
                title="Modern Dashboard UI Template",
                description="A clean, responsive React dashboard with sidebar navigation and data visualization components.",
                tech_tag=TechTag.REACT,
                category=ResourceCategory.UI_RESOURCES,
                snippet='const Dashboard = () => {\n  return (\n    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">\n      <div className="bg-white p-6 rounded-lg shadow">\n        <h3>Total Users</h3>\n        <p className="text-2xl font-bold">1,240</p>\n      </div>\n    </div>\n  );\n};',
                is_active=True
            ),
            Resource(
                id=uuid.uuid4(),
                title="FastAPI + JWT Authentication",
                description="Standard boilerplate for secure user authentication using FastAPI and OAuth2 with JWT tokens.",
                tech_tag=TechTag.PYTHON,
                category=ResourceCategory.BACKEND_RESOURCES,
                snippet='from fastapi import FastAPI, Depends\nfrom fastapi.security import HTTPBearer\n\napp = FastAPI()\nsecurity = HTTPBearer()\n\n@app.post("/login")\ndef login(credentials: dict):\n    # Authentication logic\n    return {"access_token": "jwt_token"}',
                is_active=True
            ),
            Resource(
                id=uuid.uuid4(),
                title="Android Clean Architecture Starter",
                description="Base project structure for Android using MVVM, Hilt for DI, and Retrofit for networking.",
                tech_tag=TechTag.JAVA,
                category=ResourceCategory.MOBILE_RESOURCES,
                snippet='// MainActivity.java\npublic class MainActivity extends AppCompatActivity {\n    @Override\n    protected void onCreate(Bundle savedInstanceState) {\n        super.onCreate(savedInstanceState);\n        setContentView(R.layout.activity_main);\n    }\n}',
                is_active=True
            ),
            Resource(
                id=uuid.uuid4(),
                title="PostgreSQL User Schema",
                description="Optimized SQL schema for handling users, profiles, and subscription tracking.",
                tech_tag=TechTag.SQL,
                category=ResourceCategory.BACKEND_RESOURCES,
                snippet='CREATE TABLE users (\n    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),\n    email VARCHAR(255) UNIQUE NOT NULL,\n    full_name VARCHAR(255) NOT NULL,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n);\n\nCREATE TABLE subscriptions (\n    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),\n    user_id UUID REFERENCES users(id),\n    is_active BOOLEAN DEFAULT FALSE,\n    start_date TIMESTAMP,\n    end_date TIMESTAMP\n);',
                is_active=True
            ),
            Resource(
                id=uuid.uuid4(),
                title="Responsive Landing Page Components",
                description="Collection of Tailwind CSS components for hero sections, features, and pricing tables.",
                tech_tag=TechTag.UI,
                category=ResourceCategory.UI_RESOURCES,
                snippet='<section class="py-20 bg-gradient-to-r from-blue-600 to-purple-600">\n  <div class="max-w-7xl mx-auto px-4 text-center">\n    <h1 class="text-5xl font-bold text-white mb-6">\n      Build Better Projects\n    </h1>\n    <p class="text-xl text-blue-100 mb-8">\n      Professional templates for Nigerian students\n    </p>\n    <button class="bg-white text-blue-600 px-8 py-3 rounded-lg font-bold">\n      Get Started\n    </button>\n  </div>\n</section>',
                is_active=True
            )
        ]
        
        for resource in resources:
            db.add(resource)
        
        db.commit()
        print("Sample data created successfully!")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()