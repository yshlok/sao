# Slip 12 — Jenkins CI with Git & Docker Containerization

---

## Q.1) Applying CI Principles to Web Development Using Jenkins and Git `[13 M]`

### Step-by-Step Instructions (Windows 10)
1. **Create Web App & Push to GitHub:**
   - Create folder `CIWebApp` with `index.html`:
     ```html
     <h1>Jenkins + Git Continuous Integration Demo</h1>
     ```
   - Push to GitHub:
     ```powershell
     cd CIWebApp
     git init
     git add index.html
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/<YOUR_USERNAME>/CIWebApp.git
     git push -u origin main
     ```
2. **Create Jenkins Job (`http://localhost:8080`):**
   - Click **New Item** -> `CI-Web-Job` -> **Freestyle project** -> **OK**.
   - **Source Code Management -> Git:** paste GitHub URL, Branch Specifier: `*/main`.
   - **Triggers:** check **Poll SCM** and enter `* * * * *` (polls GitHub every minute) or **GitHub hook trigger for GITScm polling** (if using ngrok webhook).
   - **Build Steps -> Execute Windows batch command:**
     ```bat
     echo Building Web Application...
     type index.html
     xcopy /Y index.html "C:\nginx\html\"
     ```
   - Click **Save** -> **Build Now**.
3. **Verify CI:** Edit `index.html`, commit, and `git push origin main` -> Jenkins triggers automatically and updates Console Output / site!

---

## Q.2) Containerize a basic application and deploy it using Docker `[13 M]`

1. Create `Desktop\DockerWeb` with `index.html` and `Dockerfile` (paste in PowerShell):
   ```powershell
   cd $HOME\Desktop
   mkdir DockerWeb
   cd DockerWeb

   @"
   <h1>Hello from Docker!</h1>
   "@ | Set-Content -Encoding Ascii index.html

   @"
   FROM nginx:alpine
   COPY index.html /usr/share/nginx/html/index.html
   "@ | Set-Content -Encoding Ascii Dockerfile
   ```
2. Build and run container:
   ```powershell
   docker build -t my-web-app .
   docker run -d --name my-web -p 8080:80 my-web-app
   ```
3. Verify `docker ps` and open **`http://localhost:8080`** in browser.
