# Slip 02 — Docker Containerization & GitHub History

---

## Q.1) Docker and Containerization (Nginx + HTML on `localhost:8080`, then Stop & Remove) `[13 M]`

### Before Starting
- Open **Docker Desktop** on Windows 10 and wait until the bottom-left icon turns green (**Engine running**).
- Check in PowerShell: `docker --version`

### Task 1: Dockerfile Creation and Build
1. **Create a new folder and `index.html`:**
   ```powershell
   mkdir DockerDemo
   cd DockerDemo
   ```
   Create `index.html` inside `DockerDemo`:
   ```html
   <!DOCTYPE html>
   <html>
   <head><title>Docker Demo</title></head>
   <body><h1>Hello from Nginx Docker Container!</h1></body>
   </html>
   ```
2. **Create a file named `Dockerfile` (exact spelling, NO `.txt` extension!):**
   ```dockerfile
   FROM nginx:alpine
   COPY index.html /usr/share/nginx/html/index.html
   ```
   *(Tip: In Notepad, choose "All Files" when saving so it doesn't save as `Dockerfile.txt`.)*
3. **Build and tag the Docker image:**
   ```powershell
   docker build -t my-nginx-app:v1 .
   ```
   Verify image exists: `docker images`

### Task 2: Running and Managing Containers
4. **Run the container mapping host port `8080` to container port `80`:**
   ```powershell
   docker run -d --name web-demo -p 8080:80 my-nginx-app:v1
   ```
5. **Verify in Browser:**
   - Open Chrome/Edge and go to **`http://localhost:8080`**
   - You will see `Hello from Nginx Docker Container!` (**Show this to examiner before stopping!**)
6. **Check running container, then stop and remove it:**
   ```powershell
   docker ps
   docker stop web-demo
   docker rm web-demo
   docker ps -a
   ```

---

## Q.2) Push project to GitHub, perform operations, and display chronological commit history `[13 M]`

### Step-by-Step Instructions
1. **Create an empty repo on GitHub:**
   - Open `github.com` -> click **`+`** (top right) -> **New repository**.
   - Name it `DevOpsDemo`, keep **Public**, leave README unchecked -> click **Create repository**.
   - Copy the HTTPS URL (`https://github.com/<YOUR_USERNAME>/DevOpsDemo.git`).
2. **Create local project and make multiple commits:**
   ```powershell
   mkdir DevOpsDemo
   cd DevOpsDemo
   git init
   echo "Version 1" > notes.txt
   git add notes.txt
   git commit -m "First commit: created notes.txt"

   echo "Version 2" >> notes.txt
   git add notes.txt
   git commit -m "Second commit: added Version 2"

   echo "Version 3" >> notes.txt
   git add notes.txt
   git commit -m "Third commit: added Version 3"
   ```
3. **Link to GitHub and push:**
   ```powershell
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/DevOpsDemo.git
   git push -u origin main
   ```
4. **Display chronological history of commits (oldest -> newest):**
   ```powershell
   git log --reverse --oneline
   ```
   *(Note: Normal `git log` shows newest first; `--reverse` displays commits in chronological order!)*

> **Show Examiner:** GitHub repo page with files/commits and `git log --reverse --oneline` in terminal.
