# Slip 08 — Bitbucket Separate Branch Merge & CI/CD Pipeline Outline

---

## Q.1) Create a new file on a separate branch, make changes, and merge into `main` using Bitbucket interface `[13 M]`

### Step-by-Step Instructions
1. **Create a repo on `bitbucket.org`** (with README included) and clone it locally:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/<REPO>.git
   cd <REPO>
   ```
2. **Create a separate branch, add a new file, and commit:**
   ```powershell
   git checkout -b feature
   echo "Initial content" > notes.txt
   git add notes.txt
   git commit -m "Created notes.txt on feature branch"
   ```
3. **Make additional changes to `notes.txt`, commit, and push branch:**
   ```powershell
   echo "Second line added" >> notes.txt
   git add notes.txt
   git commit -m "Updated notes.txt"
   git push -u origin feature
   ```
4. **Merge using Bitbucket Web Interface:**
   - Open your repo on **`bitbucket.org`**.
   - Click **Pull requests** (left sidebar) -> **Create pull request**.
   - Set **Source branch** = `feature` and **Destination branch** = `main`.
   - Click **Create pull request** -> Review changes -> click **Merge**.
5. **Sync local `main` branch:**
   ```powershell
   git checkout main
   git pull origin main
   ```

---

## Q.2) Outline the process of setting up a CI/CD pipeline for a web application using Jenkins, Git, and a local HTTP server `[13 M]`

### Complete Pipeline Setup Outline (Step by Step)
1. **Web Application & Git Setup:**
   - Create a simple web app (`index.html`) in a local folder.
   - Run `git init`, `git add index.html`, `git commit -m "Initial commit"`, and push to a remote GitHub repository (`main` branch).
2. **Local HTTP Server Setup (Windows 10):**
   - Install **Nginx** (`C:\nginx\html\`, run `start nginx`) or **Apache/XAMPP** (`C:\xampp\htdocs\`).
   - Confirm the server runs on `http://localhost` (or configured port like `8000`).
3. **Jenkins Installation & Configuration:**
   - Install Jenkins (runs on `http://localhost:8080`) and install the **Git** and **GitHub** plugins.
   - Add GitHub credentials (Personal Access Token) in **Manage Jenkins > Credentials**.
   - Create a **Freestyle project** -> **Source Code Management: Git** -> enter GitHub Repo URL and branch `*/main`.
   - Under **Triggers**, enable **GitHub hook trigger for GITScm polling**.
4. **Webhook Setup (Automated Trigger):**
   - Run `ngrok http 8080` so GitHub can reach your local Jenkins server.
   - In GitHub Repo -> **Settings > Webhooks > Add webhook**:
     - Payload URL: `https://<ngrok-url>/github-webhook/`
     - Content type: `application/json`
     - Event: **Just the push event**.
5. **Build & Deployment Execution:**
   - Under **Build Steps**, add **Execute Windows batch command** (or **Execute shell** on Linux) to copy/deploy updated files to the HTTP server directory:
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
   - Whenever code is pushed to GitHub, the webhook triggers Jenkins -> Jenkins pulls the latest `index.html` -> copies it to the HTTP server -> refreshing `http://localhost` shows the live update immediately.
