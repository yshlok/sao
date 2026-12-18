# Slip 13 — Bitbucket `development` PR Review & Full Jenkins-GitHub-Webhook CI/CD

---

## Q.1) Bitbucket Repository and Branch Management (`development` -> `main` with PR Review & Comment) `[13 M]`

### Task 1: Repository Setup and Branching
1. Create a repo on **`bitbucket.org`** (Include README: Yes) -> click **Clone** -> copy HTTPS URL.
2. Locally:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/<REPO>.git
   cd <REPO>
   git checkout -b development
   echo "Development branch file" > dev.txt
   git add dev.txt
   git commit -m "Added dev.txt on development branch"
   git push -u origin development
   ```

### Task 2: Pull Request and Code Review
1. On **`bitbucket.org`** -> **Pull requests** -> **Create pull request**.
2. Set **Source** = `development`, **Destination** = `main`.
3. In the **Reviewers** box, add a reviewer (or assign yourself / self-review) -> click **Create pull request**.
4. Open the PR -> scroll to the file diff or Comments box -> write a comment (e.g., `"Self-reviewed: dev.txt looks good"`) -> click **Save**.
5. Click **Merge** to merge `development` into `main`.

---

## Q.2) Automated Deployment with Jenkins and GitHub (Artifacts, Status, Webhook, Local Server) `[13 M]`

### Task 1: Configure Jenkins with GitHub
1. Ensure Jenkins is running at **`http://localhost:8080`**.
2. Push `Sample_Projects\WebCICD\index.html` (and `Dockerfile` if using Docker) to a new GitHub repo `main` branch.
3. In Jenkins: **Manage Jenkins > Credentials > System > Global credentials > Add Credentials** -> Username + GitHub PAT (if private repo).

### Task 2: Create CI/CD Job (Clone, Build, Archive Artifacts, Post-build)
1. **New Item** -> `Automated-Web-Deploy` -> **Freestyle project** -> **OK**.
2. **Source Code Management -> Git:** enter GitHub Repo URL and Branch `*/main`.
3. **Triggers:** check **`GitHub hook trigger for GITScm polling`**.
4. **Build Steps -> Execute Windows batch command** (Task 3 Deployment):
   ```bat
   xcopy /Y index.html "C:\nginx\html\"
   ```
   *(Or if deploying with Docker:)*
   ```bat
   docker rm --force container1 || exit /b 0
   docker build -t nginx-image1 .
   docker run -d -p 8081:80 --name container1 nginx-image1
   ```
5. **Post-build Actions -> Add post-build action:**
   - Select **Archive the artifacts** -> **Files to archive:** `index.html` (or `**/*`).
   - Optionally add **Set GitHub commit status (universal)** to report build status back to GitHub.
6. Click **Save**.

### Task 3: GitHub Webhook Setup & Test
1. Run `ngrok http 8080` -> copy `https://xxxx.ngrok-free.dev`.
2. On GitHub Repo -> **Settings > Webhooks > Add webhook**:
   - **Payload URL:** `https://xxxx.ngrok-free.dev/github-webhook/`
   - **Content type:** `application/json` | **Event:** `Just the push event` -> **Add webhook**.
3. Edit `index.html` -> `git add .` -> `git commit -m "Test auto deploy"` -> `git push origin main`.
4. Verify Jenkins triggers automatically, archives `index.html`, and updates `http://localhost` (or `8081`)!
