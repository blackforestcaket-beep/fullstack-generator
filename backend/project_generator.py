# project_generator.py
import os
import json
import zipfile
import shutil
import uuid
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum

# AI Integration (Choose one)
# Option 1: DeepSeek API
import requests
# Option 2: OpenAI GPT
# import openai
# Option 3: Gemini
# import google.generativeai as genai

@dataclass
class ProjectSpec:
    """Project specifications from user input"""
    description: str
    tech_stack: Dict[str, str]
    features: List[str]
    authentication_type: str = "JWT"
    database_type: str = "mongodb"
    styling_framework: str = "tailwind"
    deployment_platform: str = "vercel"

class TechStack(Enum):
    BACKEND_NODE = "node-express"
    BACKEND_PYTHON = "python-fastapi"
    BACKEND_GO = "go-gin"
    FRONTEND_REACT = "react"
    FRONTEND_NEXTJS = "nextjs"
    FRONTEND_VUE = "vue"
    DATABASE_MONGO = "mongodb"
    DATABASE_POSTGRES = "postgresql"
    DATABASE_MYSQL = "mysql"

class AIProjectGenerator:
    def __init__(self, ai_provider: str = "deepseek"):
        self.ai_provider = ai_provider
        self.temp_dir = "temp_projects"
        os.makedirs(self.temp_dir, exist_ok=True)
        
    def analyze_prompt(self, user_prompt: str) -> ProjectSpec:
        """Analyze user prompt to extract project specifications"""
        # Use AI to analyze the prompt
        ai_response = self._call_ai(f"""
        Analyze this project request and extract:
        1. Main purpose/description
        2. Key features needed
        3. Recommended tech stack
        4. Database requirements
        
        User request: {user_prompt}
        
        Return as JSON with keys: description, features, tech_stack, database_type
        """)
        
        try:
            spec_data = json.loads(ai_response)
            return ProjectSpec(
                description=spec_data.get("description", user_prompt),
                tech_stack=spec_data.get("tech_stack", {"backend": "node-express", "frontend": "react"}),
                features=spec_data.get("features", []),
                database_type=spec_data.get("database_type", "mongodb")
            )
        except:
            # Fallback parsing
            return ProjectSpec(
                description=user_prompt,
                tech_stack={"backend": "node-express", "frontend": "react"},
                features=["Basic CRUD operations"],
                database_type="mongodb"
            )
    
    def generate_project(self, project_spec: ProjectSpec) -> str:
        """Generate complete project structure"""
        project_id = str(uuid.uuid4())[:8]
        project_path = os.path.join(self.temp_dir, f"project_{project_id}")
        os.makedirs(project_path, exist_ok=True)
        
        # Generate folder structure
        self._create_folder_structure(project_path, project_spec)
        
        # Generate individual components
        self._generate_backend(project_path, project_spec)
        self._generate_frontend(project_path, project_spec)
        self._generate_database(project_path, project_spec)
        self._generate_docker_files(project_path, project_spec)
        self._generate_env_files(project_path, project_spec)
        self._generate_deployment_files(project_path, project_spec)
        self._generate_documentation(project_path, project_spec)
        
        # Create package.json / requirements.txt
        self._generate_package_files(project_path, project_spec)
        
        return project_path
    
    def _create_folder_structure(self, project_path: str, spec: ProjectSpec):
        """Create standardized folder structure"""
        folders = [
            "backend",
            "frontend",
            "backend/src",
            "backend/src/controllers",
            "backend/src/models",
            "backend/src/routes",
            "backend/src/middlewares",
            "backend/src/utils",
            "frontend/src",
            "frontend/src/components",
            "frontend/src/pages",
            "frontend/src/hooks",
            "frontend/src/utils",
            "docker",
            "docs",
            "scripts"
        ]
        
        for folder in folders:
            os.makedirs(os.path.join(project_path, folder), exist_ok=True)
    
    def _generate_backend(self, project_path: str, spec: ProjectSpec):
        """Generate backend code based on tech stack"""
        backend_type = spec.tech_stack.get("backend", "node-express")
        
        prompt = f"""
        Generate complete backend code for:
        Project: {spec.description}
        Features: {', '.join(spec.features)}
        Backend: {backend_type}
        Database: {spec.database_type}
        Authentication: {spec.authentication_type}
        
        Include:
        1. Main server file
        2. Authentication system
        3. API routes for all features
        4. Database models
        5. Middleware (error handling, validation)
        6. Configuration files
        """
        
        backend_code = self._call_ai(prompt)
        
        # Parse and write files
        files = self._parse_ai_response_to_files(backend_code)
        for filepath, content in files.items():
            full_path = os.path.join(project_path, "backend", filepath)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, 'w') as f:
                f.write(content)
    
    def _generate_frontend(self, project_path: str, spec: ProjectSpec):
        """Generate frontend code"""
        frontend_type = spec.tech_stack.get("frontend", "react")
        
        prompt = f"""
        Generate complete frontend code for:
        Project: {spec.description}
        Features: {', '.join(spec.features)}
        Frontend: {frontend_type}
        Styling: {spec.styling_framework}
        
        Include:
        1. Main App component/structure
        2. Pages for all features
        3. Components (Navigation, Forms, etc.)
        4. State management
        5. API integration
        6. Styling setup
        """
        
        frontend_code = self._call_ai(prompt)
        files = self._parse_ai_response_to_files(frontend_code)
        
        for filepath, content in files.items():
            full_path = os.path.join(project_path, "frontend", filepath)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, 'w') as f:
                f.write(content)
    
    def _generate_database(self, project_path: str, spec: ProjectSpec):
        """Generate database models and migrations"""
        prompt = f"""
        Generate database schema and models for:
        Project: {spec.description}
        Database: {spec.database_type}
        Features: {', '.join(spec.features)}
        
        Include:
        1. Database schema design
        2. Model definitions
        3. Migration scripts if needed
        4. Seed data if applicable
        """
        
        db_code = self._call_ai(prompt)
        files = self._parse_ai_response_to_files(db_code)
        
        for filepath, content in files.items():
            full_path = os.path.join(project_path, "backend/src/models", filepath)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, 'w') as f:
                f.write(content)
    
    def _generate_docker_files(self, project_path: str, spec: ProjectSpec):
        """Generate Docker and Docker Compose files"""
        # Dockerfile for backend
        backend_docker = f"""
        FROM node:18-alpine
        WORKDIR /app
        COPY package*.json ./
        RUN npm install
        COPY . .
        EXPOSE 5000
        CMD ["npm", "start"]
        """
        
        # Docker Compose
        docker_compose = f"""
        version: '3.8'
        services:
          backend:
            build: ./backend
            ports:
              - "5000:5000"
            environment:
              - NODE_ENV=production
              - DATABASE_URL=${{DATABASE_URL}}
            depends_on:
              - database
            
          frontend:
            build: ./frontend
            ports:
              - "3000:3000"
            depends_on:
              - backend
            
          database:
            image: {self._get_db_image(spec.database_type)}
            ports:
              - "27017:27017"
            environment:
              - MONGO_INITDB_ROOT_USERNAME=admin
              - MONGO_INITDB_ROOT_PASSWORD=password
            volumes:
              - db_data:/data/db
        
        volumes:
          db_data:
        """
        
        with open(os.path.join(project_path, "backend/Dockerfile"), 'w') as f:
            f.write(backend_docker)
        
        with open(os.path.join(project_path, "docker-compose.yml"), 'w') as f:
            f.write(docker_compose)
    
    def _generate_env_files(self, project_path: str, spec: ProjectSpec):
        """Generate environment configuration files"""
        backend_env = f"""
        # Backend Configuration
        PORT=5000
        NODE_ENV=development
        
        # Database
        DATABASE_URL={self._get_db_url_template(spec.database_type)}
        
        # Authentication
        JWT_SECRET=your_jwt_secret_key_change_in_production
        JWT_EXPIRES_IN=7d
        
        # API Keys (Add as needed)
        STRIPE_SECRET_KEY=sk_test_your_stripe_key
        SENDGRID_API_KEY=your_sendgrid_key
        AWS_ACCESS_KEY=your_aws_access_key
        AWS_SECRET_KEY=your_aws_secret_key
        
        # Frontend URL
        CLIENT_URL=http://localhost:3000
        """
        
        frontend_env = f"""
        # Frontend Configuration
        REACT_APP_API_URL=http://localhost:5000/api
        REACT_APP_NAME={spec.description}
        REACT_APP_VERSION=1.0.0
        """
        
        with open(os.path.join(project_path, "backend/.env.example"), 'w') as f:
            f.write(backend_env)
        
        with open(os.path.join(project_path, "frontend/.env.example"), 'w') as f:
            f.write(frontend_env)
    
    def _generate_deployment_files(self, project_path: str, spec: ProjectSpec):
        """Generate deployment configuration"""
        deployment_files = {
            "vercel.json": self._generate_vercel_config(),
            ".github/workflows/deploy.yml": self._generate_github_actions(),
            "nginx.conf": self._generate_nginx_config()
        }
        
        for filepath, content in deployment_files.items():
            full_path = os.path.join(project_path, filepath)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, 'w') as f:
                f.write(content)
    
    def _generate_documentation(self, project_path: str, spec: ProjectSpec):
        """Generate README and documentation"""
        readme = f"""
        # {spec.description}
        
        ## Project Overview
        {spec.description}
        
        ## Features
        {chr(10).join(['- ' + feature for feature in spec.features])}
        
        ## Tech Stack
        - Backend: {spec.tech_stack.get('backend')}
        - Frontend: {spec.tech_stack.get('frontend')}
        - Database: {spec.database_type}
        - Authentication: {spec.authentication_type}
        
        ## Getting Started
        
        ### Prerequisites
        - Node.js 18+
        - Docker (optional)
        - {self._get_db_prerequisite(spec.database_type)}
        
        ### Installation
        1. Clone the repository
        2. Configure environment variables:
           ```bash
           cp backend/.env.example backend/.env
           cp frontend/.env.example frontend/.env
           ```
        3. Install dependencies:
           ```bash
           cd backend && npm install
           cd ../frontend && npm install
           ```
        
        ### Running Locally
        ```bash
        # Start backend
        cd backend
        npm run dev
        
        # Start frontend (in new terminal)
        cd frontend
        npm start
        ```
        
        ### Docker Setup
        ```bash
        docker-compose up --build
        ```
        
        ## API Documentation
        See `docs/api.md` for detailed API documentation.
        
        ## Deployment
        See deployment guides in `docs/deployment/`.
        """
        
        with open(os.path.join(project_path, "README.md"), 'w') as f:
            f.write(readme)
    
    def _generate_package_files(self, project_path: str, spec: ProjectSpec):
        """Generate package.json and requirements.txt"""
        # Backend package.json
        backend_package = {
            "name": "backend",
            "version": "1.0.0",
            "scripts": {
                "start": "node src/server.js",
                "dev": "nodemon src/server.js",
                "test": "jest"
            },
            "dependencies": {
                "express": "^4.18.0",
                "mongoose": "^7.0.0",
                "jsonwebtoken": "^9.0.0",
                "bcryptjs": "^2.4.3",
                "cors": "^2.8.5",
                "dotenv": "^16.0.0"
            },
            "devDependencies": {
                "nodemon": "^2.0.0",
                "jest": "^29.0.0"
            }
        }
        
        with open(os.path.join(project_path, "backend/package.json"), 'w') as f:
            json.dump(backend_package, f, indent=2)
    
    def create_zip(self, project_path: str) -> str:
        """Create zip file of the project"""
        zip_path = f"{project_path}.zip"
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(project_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, project_path)
                    zipf.write(file_path, arcname)
        return zip_path
    
    def _call_ai(self, prompt: str) -> str:
        """Call AI provider with prompt"""
        # Implementation depends on the AI provider
        if self.ai_provider == "deepseek":
            return self._call_deepseek(prompt)
        elif self.ai_provider == "openai":
            return self._call_openai(prompt)
        elif self.ai_provider == "gemini":
            return self._call_gemini(prompt)
        else:
            # Mock response for demo
            return self._mock_ai_response(prompt)
    
    def _call_deepseek(self, prompt: str) -> str:
        """Call DeepSeek API"""
        # Implementation for DeepSeek API
        # api_key = os.getenv("DEEPSEEK_API_KEY")
        # headers = {"Authorization": f"Bearer {api_key}"}
        # response = requests.post(...)
        # return response.text
        return self._mock_ai_response(prompt)
    
    def _parse_ai_response_to_files(self, ai_response: str) -> Dict[str, str]:
        """Parse AI response into file structure"""
        # This parses the AI response which should include file paths and content
        # Format: ```path/to/file.js\ncode\ncode\n```
        files = {}
        lines = ai_response.split('\n')
        current_file = None
        current_content = []
        
        for line in lines:
            if line.startswith('```') and not current_file:
                # Start of a file
                current_file = line[3:].strip()
            elif line.startswith('```') and current_file:
                # End of current file
                files[current_file] = '\n'.join(current_content)
                current_file = None
                current_content = []
            elif current_file:
                current_content.append(line)
        
        return files
    
    def _get_db_image(self, db_type: str) -> str:
        """Get Docker image for database"""
        images = {
            "mongodb": "mongo:latest",
            "postgresql": "postgres:15-alpine",
            "mysql": "mysql:8.0"
        }
        return images.get(db_type, "mongo:latest")
    
    def _get_db_url_template(self, db_type: str) -> str:
        """Get database URL template"""
        templates = {
            "mongodb": "mongodb://username:password@localhost:27017/dbname",
            "postgresql": "postgresql://username:password@localhost:5432/dbname",
            "mysql": "mysql://username:password@localhost:3306/dbname"
        }
        return templates.get(db_type, "mongodb://localhost:27017/dbname")
    
    def _mock_ai_response(self, prompt: str) -> str:
        """Mock AI response for testing"""
        return f"""
        ```src/server.js
        const express = require('express');
        const mongoose = require('mongoose');
        const cors = require('cors');
        require('dotenv').config();
        
        const app = express();
        const PORT = process.env.PORT || 5000;
        
        // Middleware
        app.use(cors());
        app.use(express.json());
        
        // Routes
        app.get('/api/health', (req, res) => {{
          res.json({{ status: 'OK', message: 'Server is running' }});
        }});
        
        // Database connection
        mongoose.connect(process.env.DATABASE_URL)
          .then(() => console.log('Connected to database'))
          .catch(err => console.error('Database connection error:', err));
        
        app.listen(PORT, () => {{
          console.log(`Server running on port ${{PORT}}`);
        }});
        ```
        
        ```src/models/User.js
        const mongoose = require('mongoose');
        
        const userSchema = new mongoose.Schema({{
          name: {{ type: String, required: true }},
          email: {{ type: String, required: true, unique: true }},
          password: {{ type: String, required: true }},
          createdAt: {{ type: Date, default: Date.now }}
        }});
        
        module.exports = mongoose.model('User', userSchema);
        ```
        """