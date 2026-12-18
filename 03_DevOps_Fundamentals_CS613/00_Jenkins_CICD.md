# Master Jenkins CI/CD Guide (Covers Slips 03, 07, 08, 12, 13, 14, 16, 18, 20, 21, 23, 24, 25)

One single Jenkins setup covers **all 13 CI/CD slips**!

---

## Step 1: Push a Simple Web App to GitHub
Copy **`Sample_Projects\WebCICD\index.html`** (and `Dockerfile` if deploying with Docker) to a new folder and push to a new empty GitHub repo:
```powershell
cd WebCICD
git init
git add .
git commit -m "Initial web app"
git branch -M main
git remote add origin https://github.com/<USERNAME>/<REPO>.git
git push -u origin main
```

## Step 2: Start Local HTTP Server (For Slips 03, 08, 13, 14, 16, 24)
- **Nginx on Windows:** Open `C:\nginx` -> run `start nginx` -> verify `http://localhost` (or port in `nginx.conf`).
- **OR Apache (XAMPP):** Open XAMPP Control Panel -> **Start** Apache (`C:\xampp\htdocs\`).
- **OR Docker container:** Skip Step 2 and use the Docker commands in Step 5!

## Step 3: Expose Local Jenkins with `ngrok` & Set GitHub Webhook
*(Needed for Webhook slips: 07, 08, 13, 24, 25. If no `ngrok`, use `Poll SCM` `* * * * *` in Jenkins.)*
1. Run in a separate terminal (keep open!):
   ```powershell
   ngrok http 8080
   ```
   Copy the `Forwarding` HTTPS URL (e.g., `https://xxxx.ngrok-free.dev`).
2. On **GitHub** -> open your repo -> **Settings > Webhooks > Add webhook**:
   - **Payload URL:** `https://xxxx.ngrok-free.dev/github-webhook/` *(must end with `/github-webhook/`!)*
   - **Content type:** `application/json`
   - **Events:** `Just the push event`
   - Click **Add webhook** (wait a few seconds and refresh for green checkmark).

## Step 4: Configure Jenkins Job (`http://localhost:8080`)
1. Open **`http://localhost:8080`** -> log in -> click **New Item**.
2. Enter name (e.g., `Web-CICD-Job`) -> select **Freestyle project** -> **OK**.
3. **Source Code Management:**
   - Choose **Git**.
   - **Repository URL:** `https://github.com/<USERNAME>/<REPO>.git`
   - **Credentials:** select your GitHub credentials (add PAT under *Manage Jenkins > Credentials* if private repo).
   - **Branch Specifier:** change `*/master` to **`*/main`**.
4. **Triggers:**
   - Check **`GitHub hook trigger for GITScm polling`** *(for Webhook)*.
   - *(Optional backup if webhook blocked)* Check **`Poll SCM`** and type `* * * * *`.

## Step 5: Add Build & Post-Build Steps
Under **Build Steps -> Add build step -> Execute Windows batch command**:
- **Option A — Deploy to Local Nginx / Apache Server:**
  ```bat
  xcopy /Y index.html "C:\nginx\html\"
  ```
  *(Or `"C:\xampp\htdocs\"` for Apache/XAMPP.)*
- **Option B — Deploy as Docker Container (use port `8081` because Jenkins uses `8080`!):**
  ```bat
  docker rm --force container1 || exit /b 0
  docker build -t nginx-image1 .
  docker run -d -p 8081:80 --name container1 nginx-image1
  ```

*(Only for **Slip 13**)* Under **Post-build Actions -> Add post-build action**:
- **Archive the artifacts** -> Files to archive: `index.html`
- **Set GitHub commit status (universal)** (if plugin installed)

Click **Save**.

## Step 6: Trigger & Verify Automated CI/CD
1. Edit `index.html` locally -> commit -> `git push origin main`.
2. Jenkins triggers a new build automatically -> open **Console Output** to show `SUCCESS`.
3. Refresh `http://localhost` (or `http://localhost:8081`) -> show updated web page!
