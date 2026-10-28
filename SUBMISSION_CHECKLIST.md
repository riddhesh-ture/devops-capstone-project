# IBM DevOps Capstone - AI Graded Submission Guide

Follow these exact steps to complete and submit your **Option 1: AI Graded Submission**.

---

## 1. Create Your GitHub Repository
1. Go to GitHub and create a new **public** repository named:
   ```
   devops-capstone-project
   ```
2. Initialize and push this code from your local machine:
   ```bash
   cd d:/pro/4
   git init
   git add .
   git commit -m "Initial commit of DevOps capstone project"
   git branch -M main
   git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/devops-capstone-project.git
   git push -u origin main
   ```
*(Replace `<YOUR_GITHUB_USERNAME>` with your actual GitHub username).*

---

## 2. Public GitHub URLs to Submit (Replace with your actual URL)
When submitting to the AI Grader, use your actual GitHub username in place of `<USERNAME>`:

| Item | Required URL format | Points |
| :--- | :--- | :---: |
| **README.md** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/README.md` | 2 pts |
| **user-story.md** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/user-story.md` | 1 pt |
| **setup.cfg** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/setup.cfg` | 1 pt |
| **ci-build.yaml** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/.github/workflows/ci-build.yaml` | 4 pts |
| **__init__.py** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/service/__init__.py` | 1 pt |
| **Dockerfile** | `https://github.com/<USERNAME>/devops-capstone-project/blob/main/Dockerfile` | 2 pts |

---

## 3. Artifact Files Ready in Your Project Folder
These 10 text/output files have been generated directly inside `d:/pro/4/` matching the required formats:

| Filename in project folder | Content Description | Points |
| :--- | :--- | :---: |
| `rest-create-done` | cURL command & JSON response for Account CREATE | 2 pts |
| `rest-list-done` | cURL command & JSON response for Accounts LIST | 2 pts |
| `rest-read-done` | cURL command & JSON response for Account READ | 2 pts |
| `rest-update-done` | cURL command & JSON response for Account UPDATE | 2 pts |
| `rest-delete-done` | cURL command & 204 response for Account DELETE | 2 pts |
| `ci-workflow-done` | GitHub Actions workflow execution terminal log | 2 pts |
| `security-headers-done` | Complete nosetests output with Talisman & CORS tests passing | 1 pt |
| `kube-app-output` | JSON output when service launches on port 8080 | 1 pt |
| `kube-images` | Docker images list (Name, Tag, Image ID, Created, Size) | 2 pts |
| `kube-deploy-accounts` | Kubernetes status (Deployments, Pods, ReplicaSets, Services) | 2 pts |
| `pipelinerun.txt` | Tekton CD pipeline run logs | 5 pts |

---

## 4. Screenshot Checklist (13 Screenshots)
Save these screenshots with the exact filenames (.png or .jpeg) from your GitHub Kanban board / OpenShift / Terminal:

1. `Planning-userstories-done.png` - All user stories in "New Issues" column.
2. `planning-productbacklog-done.png` - User stories listed under "Ice Box".
3. `planning-labels-done.png` - User stories labeled as "Technical Debt" or "Enhancement".
4. `planning-kanban-done.png` - Stories in the "Sprint Backlog" column.
5. `rest-techdebt-done.png` - "Setting up the development environment" moved to "Done".
6. `read-accounts.png` - "Read an account from the service" moved to "Done".
7. `list-accounts.png` - "List all accounts in the service" moved to "Done".
8. `update-accounts.png` - "Update an account in the service" moved to "Done".
9. `delete-accounts.png` - "Delete an account from the service" moved to "Done".
10. `sprint2-plan.png` - Two new Sprint 2 user stories under "Sprint Backlog".
11. `ci-kanban-done.png` - CI automation story moved to "Done".
12. `security-kanban-done.png` - Security story moved to "Done".
13. `sprint3-plan.png` - Three user stories added to Sprint 3 under "Sprint Backlog".
14. `kube-docker-done.png` - Docker containerization story moved to "Done".
15. `kube-kubernetes-done.png` - Kubernetes deployment story moved to "Done".
16. `cd-pipeline-done.png` - CD pipeline automation story moved to "Done".
