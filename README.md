# CivicLens
CivicLens 🏙️
A smarter way to report, track, and resolve urban problems.
CivicLens is an API-based civic engagement platform designed to connect citizens with the people responsible for maintaining and improving their cities.
It provides a centralized platform where citizens can report urban problems, share information, participate in their community, and track the progress of reported issues.
Through interactive maps, transparent report tracking, and communication tools, CivicLens aims to make urban management more accessible, organized, and transparent.
✨ Features
📍 Urban Issue Reporting
Submit reports about urban problems.
Specify the exact location of an issue using geographical coordinates.
Browse reports submitted by other citizens.
Track the current status of submitted reports.
🗺️ Location-Based System
Store geographical coordinates for every report.
Display reported issues on an interactive map.
Help citizens identify problems in their surrounding areas.
📊 Report Management
Dedicated staff management functionality.
Review and accept submitted reports.
Update report statuses throughout the resolution process.
Maintain a history of status changes through report updates.
Track the progress of reported problems.
👍 Community Voting
Allow users to vote on reports.
Prevent duplicate votes.
Help identify issues that deserve more attention.
👤 User Management
User registration and authentication.
Profile management.
Different user roles and permissions.
Separate capabilities for civilians and staff members.
💬 Messaging System
Private conversations between users.
Send and manage messages.
Conversation history.
Message read receipts.
📰 Blog System
Publish and browse articles.
Organize posts using categories and tags.
View individual blog posts.
Search and discover content.
🛠️ Technologies
CivicLens is built using the following technologies:
Technology
Purpose
Python
Main programming language
Django
Backend framework
Django REST Framework
RESTful API development
Django ORM
Database operations
Docker
Containerization
Docker Compose
Container management
Pillow
Image processing
django-filter
API filtering
drf-yasg
API documentation generation
🏗️ Architecture
CivicLens follows an API-based architecture.
The backend is responsible for business logic, authentication, authorization, data management, and communication between different parts of the application.
The frontend communicates with the backend through REST API endpoints and receives structured JSON responses.
              ┌─────────────────────┐
              │      Frontend       │
              │                     │
              │   HTML / CSS / JS   │
              └──────────┬──────────┘
                         │
                         │ HTTP Requests
                         │ JSON Responses
                         │
              ┌──────────▼──────────┐
              │     Django REST     │
              │      Framework      │
              └──────────┬──────────┘
                         │
              ┌──────────▼──────────┐
              │    Django Backend   │
              │                     │
              │  Authentication     │
              │  Reports            │
              │  Voting             │
              │  Messaging          │
              │  Blog               │
              │  User Management    │
              └──────────┬──────────┘
                         │
              ┌──────────▼──────────┐
              │      Database       │
              └─────────────────────┘
🚀 Getting Started
Prerequisites
Before running CivicLens, make sure you have installed:
Python 3.10 or later
Docker
Docker Compose
1. Clone the repository
git clone https://github.com/c0mmos/CivicLens.git

cd CivicLens
2. Run with Docker Compose
Build and start the backend:
docker compose up --build
3. Apply database migrations
Open another terminal:
docker compose exec backend_project python manage.py migrate
4. Create a superuser
docker compose exec backend_project python manage.py createsuperuser
5. Access the backend
The development server should be available at:
http://localhost:8000/
📚 API Documentation
CivicLens uses Django REST Framework to provide RESTful API endpoints.
The API supports structured JSON communication between the frontend and backend.
API documentation is generated using drf-yasg.
If Swagger and ReDoc routes are enabled in the project URL configuration, they can be used to explore available endpoints and understand their request and response structures.
🔐 Security and Permissions
CivicLens uses role-based access control to separate the responsibilities of different users.
The platform distinguishes between:
Civilians: Submit reports, participate in voting, communicate with other users, and browse content.
Staff: Review reports, manage their progress, and update their statuses.
Administrators: Manage platform operations and user permissions.
Access to protected operations is enforced on the backend.
📁 Project Structure
CivicLens/
│
├── core/
│   ├── manage.py
│   └── ...
│
├── docker-compose.yml
├── dockerfile
├── requirements.txt
├── .gitignore
├── LICENSE.md
└── README.md
🎯 Project Goals
CivicLens aims to:
Improve communication between citizens and urban management teams.
Make reporting urban problems easier.
Increase transparency in the resolution process.
Encourage community participation.
Provide an organized system for managing urban issues.
👨‍💻 Developer
Developed by Pouria Dadkhah
CivicLens is a project developed for a school web-development competition, with the goal of demonstrating practical backend development, API design, database management, and full-stack integration.
📄 License
See LICENSE.md for licensing information.
A few things I'd improve before publishing this README
There are three things worth doing:
Add screenshots: A screenshot of the dashboard, interactive map, report details, and messaging interface would make the repository considerably more attractive.
Add API examples: Include a few real request/response examples for authentication, reports, and voting.
Update the Docker configuration: Your current Compose configuration uses SECRET_KEY=test and DEBUG=True. That's fine for local development, but don't present it as production-ready configuration.