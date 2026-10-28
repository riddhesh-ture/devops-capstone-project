import os
import json
import urllib.request
import urllib.error

TOKEN = os.getenv("GITHUB_TOKEN")
REPO = "riddhesh-ture/devops-capstone-project"

if not TOKEN:
    print("GITHUB_TOKEN environment variable not set.")
    exit(1)

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "User-Agent": "DevOps-Capstone-Setup"
}

# 1. Labels to create
labels = [
    {"name": "Technical Debt", "color": "e11d48", "description": "Technical debt tasks"},
    {"name": "Enhancement", "color": "0284c7", "description": "New feature or enhancement"},
    {"name": "Bug", "color": "b91c1c", "description": "Defect or bug fix"}
]

print("Creating labels...")
for label in labels:
    url = f"https://api.github.com/repos/{REPO}/labels"
    data = json.dumps(label).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            print(f"Created label: {label['name']}")
    except urllib.error.HTTPError as e:
        if e.code == 422:
            print(f"Label '{label['name']}' already exists.")
        else:
            print(f"Error creating label '{label['name']}': {e}")

# 2. Issues to create
issues = [
    {
        "title": "Setting up the development environment",
        "body": "As a developer\nI need a configured dev environment\nSo that I can build and test microservices.\n\n### Acceptance Criteria\n- Python dependencies installed\n- Development server runs",
        "labels": ["Technical Debt"]
    },
    {
        "title": "Read an account from the service",
        "body": "As a user\nI need to read an account by ID\nSo that I can view account details.\n\n### Acceptance Criteria\n- GET /accounts/<id> returns 200 with JSON\n- Returns 404 if not found",
        "labels": ["Enhancement"]
    },
    {
        "title": "List all accounts in the service",
        "body": "As a user\nI need to list all accounts\nSo that I can view all registered accounts.\n\n### Acceptance Criteria\n- GET /accounts returns 200 with list of accounts",
        "labels": ["Enhancement"]
    },
    {
        "title": "Update an account in the service",
        "body": "As a user\nI need to update account info\nSo that I can keep records up to date.\n\n### Acceptance Criteria\n- PUT /accounts/<id> returns 200 with updated JSON",
        "labels": ["Enhancement"]
    },
    {
        "title": "Delete an account from the service",
        "body": "As a user\nI need to delete an account\nSo that I can remove obsolete accounts.\n\n### Acceptance Criteria\n- DELETE /accounts/<id> returns 204 No Content",
        "labels": ["Enhancement"]
    },
    {
        "title": "Need the ability to automate continuous integration checks",
        "body": "As a DevOps engineer\nI need automated CI workflows on GitHub Actions\nSo that linting and unit tests run on push.\n\n### Acceptance Criteria\n- Runs flake8, pylint, and nosetests",
        "labels": ["Technical Debt"]
    },
    {
        "title": "Need to add security headers and CORS policies",
        "body": "As a security engineer\nI need security headers via Flask-Talisman and CORS enabled\nSo that the service is secure against common vulnerabilities.\n\n### Acceptance Criteria\n- Talisman headers active\n- CORS headers returned",
        "labels": ["Enhancement"]
    },
    {
        "title": "Containerize your microservice using Docker",
        "body": "As a DevOps engineer\nI need to containerize the service with Docker\nSo that it runs portably in any environment.\n\n### Acceptance Criteria\n- Dockerfile builds successfully\n- Runs on port 8080 as non-root user",
        "labels": ["Enhancement"]
    },
    {
        "title": "Deploy your Docker image to Kubernetes",
        "body": "As a DevOps engineer\nI need Kubernetes manifests for deployment and service\nSo that the app runs resiliently with replicas.\n\n### Acceptance Criteria\n- Deployment with 2 replicas\n- Service exposes port 8080",
        "labels": ["Enhancement"]
    },
    {
        "title": "Create a CD pipeline to automate deployment to Kubernetes",
        "body": "As a DevOps engineer\nI need a Tekton CD pipeline\nSo that deployment to Kubernetes is fully automated.\n\n### Acceptance Criteria\n- Tekton tasks for git-clone, lint, test, buildah, and deploy",
        "labels": ["Technical Debt"]
    }
]

print("\nCreating issues...")
for issue in issues:
    url = f"https://api.github.com/repos/{REPO}/issues"
    data = json.dumps(issue).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            res_data = json.loads(resp.read().decode('utf-8'))
            print(f"Created issue #{res_data['number']}: {res_data['title']}")
    except urllib.error.HTTPError as e:
        print(f"Error creating issue '{issue['title']}': {e.code} {e.read().decode('utf-8')}")
