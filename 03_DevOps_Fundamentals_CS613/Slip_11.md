# Slip 11 — Docker Basic Deployment & GitHub `project.md` Management

---

## Q.1) Containerize a basic application and deploy it using Docker `[13 M]`

### Step-by-Step Instructions (Windows 10)
1. Ensure **Docker Desktop** is running (`docker --version`).
2. Create `Desktop\DockerApp` with `index.html` and `Dockerfile` (paste in PowerShell):
   ```powershell
   cd $HOME\Desktop
   mkdir DockerApp
   cd DockerApp

   @"
   <h1>Hello, Docker! Basic Web App</h1>
   "@ | Set-Content -Encoding Ascii index.html

   @"
   FROM nginx:alpine
   COPY index.html /usr/share/nginx/html/index.html
   "@ | Set-Content -Encoding Ascii Dockerfile
   ```
3. Build the image and deploy the container on port `8080`:
   ```powershell
   docker build -t my-basic-app:latest .
   docker run -d --name basic-app -p 8080:80 my-basic-app:latest
   ```
4. **Verify:**
   - Run `docker ps` to show the running container.
   - Open **`http://localhost:8080`** in browser.

---

## Q.2) Git and GitHub Repository Management (`project.md`, `feature-branch` -> `main`) `[13 M]`

### Task 1: Repository Setup and Initial Commit
1. Create an empty repo on **`github.com`** (no README) and copy the HTTPS URL.
2. Run in PowerShell:
   ```powershell
   mkdir RepoDemo
   cd RepoDemo
   git init
   echo "# My Hypothetical Project" > project.md
   git add project.md
   git commit -m "Initial commit: added project.md"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/RepoDemo.git
   git push -u origin main
   ```

### Task 2: Branching and Merging
```powershell
git checkout -b feature-branch
echo "Additional feature changes in project.md" >> project.md
git add project.md
git commit -m "Updated project.md on feature-branch"

git checkout main
git merge feature-branch
git push origin main
```
3. Check GitHub in browser to confirm the merge is reflected on `main`.
