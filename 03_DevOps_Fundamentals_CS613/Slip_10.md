# Slip 10 — Docker "Hello, World!" & GitHub `project.md` Branch/Merge

---

## Q.1) Install Docker, create HTML "Hello, World!", Dockerfile, build, tag, run on `localhost:8080` `[13 M]`

### Step-by-Step Instructions (Windows 10)
1. **Verify Docker Desktop is installed & running:**
   ```powershell
   docker --version
   ```
   *(If not installed: download Docker Desktop for Windows from `docker.com/get-started`, install, restart if needed, and start Docker Desktop.)*
2. **Create `Desktop\DockerHello` with `index.html` and `Dockerfile` (paste in PowerShell):**
   ```powershell
   cd $HOME\Desktop
   mkdir DockerHello
   cd DockerHello

   @"
   <!DOCTYPE html>
   <html>
   <head><title>Hello Docker</title></head>
   <body><h1>Hello, World!</h1></body>
   </html>
   "@ | Set-Content -Encoding Ascii index.html

   @"
   FROM nginx:alpine
   COPY index.html /usr/share/nginx/html/index.html
   "@ | Set-Content -Encoding Ascii Dockerfile

   dir
   ```
3. **Build and tag the Docker image:**
   ```powershell
   docker build -t hello-world-web:1.0 .
   ```
4. **Run the container mapping port `8080` -> `80`:**
   ```powershell
   docker run -d --name hello-container -p 8080:80 hello-world-web:1.0
   ```
5. **Verify in Browser:** Open **`http://localhost:8080`** -> shows `Hello, World!`.

---

## Q.2) Git and GitHub Repository Management (`project.md` + `feature-branch` -> `main`) `[13 M]`

### Task 1: Repository Setup and Initial Commit
1. Create an empty repository on **`github.com`** (e.g., `ProjectMgmt`, **do NOT** add README) and copy the HTTPS URL.
2. Locally in PowerShell:
   ```powershell
   mkdir ProjectMgmt
   cd ProjectMgmt
   git init
   echo "# Hypothetical Project" > project.md
   echo "This project demonstrates Git branching and merging." >> project.md
   git add project.md
   git commit -m "Initial commit: added project.md"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/ProjectMgmt.git
   git push -u origin main
   ```

### Task 2: Branching and Merging
```powershell
git checkout -b feature-branch
echo "## Feature Details" >> project.md
echo "Added new feature description on feature-branch." >> project.md
git add project.md
git commit -m "Updated project.md in feature-branch"

git checkout main
git merge feature-branch
git push origin main
```
3. Refresh your GitHub repo in the browser to confirm the updated `project.md` is on `main`.
