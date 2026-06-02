from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import os
import uvicorn

# Initialize application
app = FastAPI(
    title="Said's Python Portfolio API",
    description="Production-ready FastAPI backend for Said's Developer Portfolio containing projects metadata and secure contact message handlers.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS Middleware for Render deployment to allow your React host to make direct requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Real production deployments should restrict this to your specific frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Schemas for validation
class ProjectSchema(BaseModel):
    id: str
    title: str
    description: str
    long_description: str
    tech: List[str]
    category: str
    features: List[str]
    code_snippet: Optional[str] = None
    github_url: Optional[str] = None
    demo_url: Optional[str] = None

class ContactRequestSchema(BaseModel):
    name: str = "Anonymous Client"
    email: EmailStr
    message: str

class ContactResponseSchema(BaseModel):
    id: str
    name: str
    email: str
    message: str
    status: str
    timestamp: str

# Mock database arrays
PROJECTS_DATABASE = [
    {
        "id": "cli-calc",
        "title": "Python Calculator (CLI)",
        "description": "An advanced Command-Line Interface calculator offering modular operations, arithmetic parser, historical logging, and extensible plugin architecture.",
        "long_description": "A pure-Python command-line calculation suite featuring custom syntax parsing, active evaluation trees, and a flexible extension system for engineering simulations. Perfect execution of standard object-oriented design patterns.",
        "tech": ["Python", "AST Parser", "UnitTesting"],
        "category": "cli",
        "features": [
            "Abstract Syntax Tree (AST) scanning for complex nested equations",
            "Configurable CLI reporting with rich error pinpointing",
            "Historical calculations logger with export to JSON/CSV formats",
            "Comprehensive unit test suite achieving 95%+ coverage"
        ],
        "code_snippet": "import ast\\nimport operator\\n# AST implementation code..."
    },
    {
        "id": "task-manager-api",
        "title": "Task Manager API (FastAPI)",
        "description": "A fast, production-ready REST API supporting multi-user assignment, asynchronous event handlers, background task queues, and automated OpenAPI documentation.",
        "long_description": "An enterprise-grade, high-performance web service built with FastAPI. Operates with JWT tokens, asynchronous handlers for lightning-fast database storage, query filters, and robust schema validation using Pydantic.",
        "tech": ["Python", "FastAPI", "Uvicorn", "SQLAlchemy", "SQLite", "Pydantic"],
        "category": "api",
        "features": [
            "Asynchronous CRUD with SQLAlchemy 2.0 and databases libraries",
            "Robust JWT Token authentication, payload parsing, and secure bcrypt password hashing",
            "Interactive Swagger UI (/docs) and ReDoc endpoints compiled automatically",
            "Strict input validation and error handlers mapping nested Pydantic schemas",
            "Throttling, CORS, and query parameters filters (search, limit, status)"
        ],
        "code_snippet": "from fastapi import FastAPI\\n# FastAPI implementation code..."
    },
    {
        "id": "py-firebase-auth",
        "title": "Simple Authentication System (Python + Firebase)",
        "description": "A lightweight administrative auth portal for secure login with token verification, email verification, and metadata sync using Pyrebase and Google API layers.",
        "long_description": "Bridges Python backend clients with Firebase Auth & Firestore. Facilitates secure registration, custom claims initialization, and state synchronization across admin dashboards using direct GCP API credentials.",
        "tech": ["Python", "Firebase Admin SDK", "Pyrebase", "Environment Secrets"],
        "category": "system",
        "features": [
            "Secure credential mapping and token decoding pipelines",
            "Direct interface with Firebase Firestore for syncing custom schema data",
            "Granular backend authorization checks using Python decorator structures",
            "Clean credential isolation using python-dotenv configuration"
        ],
        "code_snippet": "import firebase_admin\\n# Firebase auth verification code..."
    }
]

CONTACT_MESSAGES = []

@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "Welcome to Said's Portfolio API. Head to /docs for OpenAPI specifications.",
        "owner": "Said",
        "role": "Python Developer & API Architect"
    }

@app.get("/projects", response_model=List[ProjectSchema])
async def get_projects(category: Optional[str] = None):
    """
    Retrieve project metadata. Optional filtering by category (cli, api, system).
    """
    if category:
        filtered = [p for p in PROJECTS_DATABASE if p["category"].lower() == category.lower()]
        return filtered
    return PROJECTS_DATABASE

@app.post("/contact", response_model=ContactResponseSchema, status_code=status.HTTP_201_CREATED)
async def post_contact(payload: ContactRequestSchema):
    """
    Add continuous telemetry of client contact submissions.
    Real application deployment should write this object to Firestore or MongoDB.
    """
    import uuid
    from datetime import datetime

    msg_id = f"msg_{uuid.uuid4().hex[:12]}"
    new_message = {
        "id": msg_id,
        "name": payload.name,
        "email": payload.email,
        "message": payload.message,
        "status": "pending",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    # In real deployment, save to database
    CONTACT_MESSAGES.append(new_message)
    print(f"DEBUG: New Contact Form Message received: {new_message}")
    
    return new_message

if __name__ == "__main__":
    # For local testing
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
