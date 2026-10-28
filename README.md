# DevOps Capstone Project - Account Management Service

[![Build Status](https://github.com/riddhesh-ture/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg?branch=main)](https://github.com/riddhesh-ture/devops-capstone-project/actions/workflows/ci-build.yaml)

This repository contains the RESTful Account Management Microservice developed as part of the IBM DevOps and Software Engineering Capstone Project.

## Overview
The service provides a complete RESTful API for managing customer accounts with full CRUD capabilities, automated testing, continuous integration with GitHub Actions, containerization with Docker, orchestration with Kubernetes, and continuous deployment pipelines with Tekton.

## Features
- **Agile Planning & Kanban**: Tracked user stories, technical debt, and sprint backlogs using GitHub Issues and Projects.
- **RESTful API**: CRUD operations (`POST`, `GET`, `PUT`, `DELETE`) for accounts.
- **TDD & Code Quality**: Unit tests using `nosetests`, code coverage, linting with `flake8`, and static analysis with `pylint`.
- **Security**: Hardened with Flask-Talisman security headers and Flask-CORS policy enforcement.
- **CI/CD Pipeline**: GitHub Actions for automated linting and testing; Tekton CI/CD pipeline for cloud-native deployment.
- **Containerization & Kubernetes**: Docker containerization and Kubernetes manifests for resilient deployments.

## Running the Application
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
flask run -h 0.0.0.0 -p 8080
```

## Running Tests and Linting
```bash
nosetests
flake8
pylint service
```
