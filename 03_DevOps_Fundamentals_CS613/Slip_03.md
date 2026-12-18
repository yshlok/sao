# Slip 03 — Jenkins CI/CD with Local HTTP Server & GitHub Branch/Merge

---

## Q.1) Applying CI/CD Principles to Web Development Using Jenkins, Git, and Local HTTP Server (Nginx/Apache) `[13 M]`

### Step 1: Create Web App & Push to GitHub
1. Create an empty repo on GitHub (`WebCICD`) and copy its HTTPS URL.
2. Create `WebCICD\index.html` (or copy from `Sample_Projects\WebCICD\index.html`):
   ```html
   <h1>Hello! My First CI/CD Website</h1>
   ```
3. Push to GitHub:
   ```powershell
   cd WebCICD
   git init
   git add index.html
   git commit -m "Initial web app"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/WebCICD.git
   git push -u origin main
   ```

### Step 2: Start Local HTTP Server (Nginx or Apache/XAMPP on Windows 10)
- **If using Nginx:** Open `C:\nginx` in terminal -> run `start nginx`. Check `http://localhost` (or port configured in `C:\nginx\conf\nginx.conf`, e.g., `http://localhost:8000`).
- **If using XAMPP (Apache):** Open XAMPP Control Panel -> click **Start** next to **Apache** (web root is `C:\xampp\htdocs\`, served at `http://localhost`).

### Step 3: Configure Jenkins Job
1. Open browser -> **`http://localhost:8080`** -> log in to Jenkins.
2. Click **New Item** -> Enter name `Web-CICD-Job` -> select **Freestyle project** -> click **OK**.
3. **Source Code Management:**
   - Select **Git**.
   - **Repository URL:** paste `https://github.com/<YOUR_USERNAME>/WebCICD.git`.
   - **Credentials:** select your GitHub credentials (if private, or leave none for public repo).
   - **Branch Specifier:** change `*/master` to **`*/main`**.
4. **Triggers:**
   - Check **GitHub hook trigger for GITScm polling** (if using ngrok webhook), AND/OR check **Poll SCM** and type `* * * * *` (checks GitHub every 1 minute automatically!).
5. **Build Steps:**
   - Click **Add build step** -> **Execute Windows batch command**.
   - Enter (adjust path if using XAMPP `C:\xampp\htdocs\`):
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
6. Click **Save**, then click **Build Now**.

### Step 4: Verify CI/CD
1. Open `http://localhost` (or Nginx port) -> shows initial `index.html`.
2. Edit `index.html` locally -> commit and push:
   ```powershell
   git add index.html
   git commit -m "Updated heading"
   git push origin main
   ```
3. Wait for Jenkins to build (green checkmark) -> refresh browser -> updated text appears automatically!

---

## Q.2) Push project to GitHub, create branch, merge into `main`, display chronological commit history `[13 M]`

1. Create empty repo on GitHub (`BranchDemo`) and push initial commit:
   ```powershell
   mkdir BranchDemo
   cd BranchDemo
   git init
   echo "Main file" > app.txt
   git add app.txt
   git commit -m "Initial commit on main"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/BranchDemo.git
   git push -u origin main
   ```
2. Create a new branch, make changes, commit, and push branch:
   ```powershell
   git checkout -b feature
   echo "New feature added" >> app.txt
   git add app.txt
   git commit -m "Added feature line"
   git push -u origin feature
   ```
3. Switch back to `main`, merge `feature`, and push `main`:
   ```powershell
   git checkout main
   git merge feature
   git push origin main
   ```
4. Display chronological history of commits:
   ```powershell
   git log --reverse --oneline
   ```
