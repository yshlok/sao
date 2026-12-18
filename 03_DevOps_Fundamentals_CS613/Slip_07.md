# Slip 07 — GitLab Workflow & Jenkins CI using GitHub Webhook

---

## Q.1) GitLab: Push project, create branch, merge into `main`, chronological history, and Pull locally `[13 M]`

1. On **`gitlab.com`**: **New project > Create blank project** (`gitlab-demo`, Public, Initialize with README) -> copy HTTPS URL under **Code**.
2. In PowerShell:
   ```powershell
   git clone https://gitlab.com/<USERNAME>/gitlab-demo.git
   cd gitlab-demo
   git checkout -b feature
   echo "GitLab Practical" > example.txt
   git add example.txt
   git commit -m "Added example.txt"
   git push -u origin feature
   ```
3. On GitLab web page -> click **Create merge request** -> **Merge**.
4. Locally:
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```

---

## Q.2) Create CI using Webhook and deploy a project using Jenkins Execute shell `[13 M]`

### Step 1: Push Web App to GitHub
1. Create an empty GitHub repo (`JenkinsWebhookDemo`).
2. Put `index.html` inside a folder (copy `Sample_Projects\WebCICD\index.html`) and push:
   ```powershell
   cd WebCICD
   git init
   git add index.html
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/JenkinsWebhookDemo.git
   git push -u origin main
   ```

### Step 2: Expose Local Jenkins with `ngrok` & Add GitHub Webhook
*(GitHub on the internet cannot reach `localhost:8080` directly, so `ngrok` gives your PC a temporary public URL!)*
1. Open a terminal and run:
   ```powershell
   ngrok http 8080
   ```
   Copy the `Forwarding` HTTPS URL (e.g., `https://xxxx.ngrok-free.dev`). **Keep this terminal open!**
2. On **GitHub** -> open `JenkinsWebhookDemo` -> **Settings** -> **Webhooks** (left menu) -> **Add webhook**:
   - **Payload URL:** `https://xxxx.ngrok-free.dev/github-webhook/` *(don't forget `/github-webhook/` at the end!)*
   - **Content type:** `application/json`
   - **Which events:** `Just the push event`
   - Click **Add webhook** (wait a few seconds -> refresh -> green checkmark appears!).

### Step 3: Configure Jenkins Job
1. Open **`http://localhost:8080`** -> **New Item** -> `Webhook-CI-Job` -> **Freestyle project** -> **OK**.
2. **Source Code Management -> Git:** paste your GitHub repo URL, Branch Specifier: **`*/main`**.
3. **Triggers:** check **`GitHub hook trigger for GITScm polling`**.
4. **Build Steps -> Add build step -> Execute Windows batch command** *(on Linux it's "Execute shell"; on Windows 10 use "Execute Windows batch command")*:
   ```bat
   xcopy /Y index.html "C:\nginx\html\"
   ```
   *(Or if deploying with Docker:)*
   ```bat
   docker rm --force container1 || exit /b 0
   docker build -t nginx-image1 .
   docker run -d -p 8081:80 --name container1 nginx-image1
   ```
5. Click **Save**.

### Step 4: Test Automatic Webhook Trigger
1. Edit `index.html` locally -> commit -> `git push origin main`.
2. Watch Jenkins automatically start a build within seconds without clicking "Build Now"!
3. Open `http://localhost` (or `http://localhost:8081` if Docker) to show the updated website!
