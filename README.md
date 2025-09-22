# 🏥 Healthcare Analytics Platform

A FastAPI-based project simulating a healthcare data management and analytics platform.  
It demonstrates REST + GraphQL APIs, PostgreSQL integration, Redis caching, and Docker-based deployment.

## 🚀 Features
- REST API endpoints for patient management
- GraphQL API for advanced queries
- PostgreSQL database integration
- Redis for caching / async workflows
- Dockerized setup with docker-compose
- CI/CD ready (GitHub Actions, Jenkins)

## 🛠️ Tech Stack
- FastAPI, Strawberry GraphQL
- PostgreSQL, SQLAlchemy
- Redis
- Docker, docker-compose

## ⚡ Setup Instructions
```bash
git clone <repo-url>
cd healthcare-analytics-platform
docker-compose up --build
```

API available at: `http://localhost:8001/patients/`  
GraphQL Playground: `http://localhost:8001/graphql`
