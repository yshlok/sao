# Slip 25 — GitLab Branch/Merge/History & Jenkins Webhook CI Deployment

---

## Q.1) Push simple project to GitLab, create branch, merge into `main`, display chronological commit history `[13 M]`

1. On **`gitlab.com`** -> **New project > Create blank project** (`gitlab-demo`, Public, Initialize with README) -> click **Code** -> copy HTTPS URL.
2. Clone, create branch, add file, commit, and push:
   ```powershell
   git clone https://gitlab.com/<USERNAME>/gitlab-demo.git
   cd gitlab-demo
   git checkout -b feature
   echo "Hello GitLab" > app.txt
   git add app.txt
   git commit -m "Added app.txt on feature branch"
   git push -u origin feature
   ```
3. On GitLab web UI -> **Create merge request** (`feature` -> `main`) -> click **Merge**.
4. Locally pull `main` and display chronological commit history:
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```

---

## Q.2) Create CI using Webhook and deploy a project using Jenkins Execute shell `[13 M]`

1. Push `index.html` to a GitHub repo (`main` branch).
2. Run `ngrok http 8080` in terminal and copy the `https://xxxx.ngrok-free.dev` URL.
3. On GitHub Repo -> **Settings > Webhooks > Add webhook**:
   - **Payload URL:** `https://xxxx.ngrok-free.dev/github-webhook/`
   - **Content type:** `application/json` | **Event:** `Just the push event` -> **Add webhook**.
4. In Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **SCM -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** check **`GitHub hook trigger for GITScm polling`**.
   - **Build Steps -> Execute Windows batch command:**
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
5. Push an edit to `index.html` -> Webhook triggers Jenkins -> deploys to local web server!
