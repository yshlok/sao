# Slip 24 — Jenkins Webhook CI Deployment & Local HTTP Server CI/CD

---

## Q.1) Create CI using Webhook and deploy a project using Jenkins Execute shell `[13 M]`

1. Push `Sample_Projects\WebCICD\index.html` (and `Dockerfile` if using Docker) to a GitHub repo `main` branch.
2. Expose local Jenkins (`localhost:8080`) using ngrok:
   ```powershell
   ngrok http 8080
   ```
   Copy the `https://xxxx.ngrok-free.dev` URL.
3. On GitHub Repo -> **Settings > Webhooks > Add webhook**:
   - **Payload URL:** `https://xxxx.ngrok-free.dev/github-webhook/`
   - **Content type:** `application/json` | **Event:** `Just the push event` -> **Add webhook**.
4. In Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **SCM -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** check **`GitHub hook trigger for GITScm polling`**.
   - **Build Steps -> Execute Windows batch command**:
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
     *(Or Docker deploy:)*
     ```bat
     docker rm --force container1 || exit /b 0
     docker build -t nginx-image1 .
     docker run -d -p 8081:80 --name container1 nginx-image1
     ```
5. Push a change to `index.html` -> Webhook triggers Jenkins automatically -> deploys!

---

## Q.2) Applying CI/CD Principles Using Jenkins, Git, and Local HTTP Server (Nginx/Apache) `[13 M]`

1. Ensure local Nginx (`C:\nginx\nginx.exe`) or Apache/XAMPP (`C:\xampp\htdocs\`) is running.
2. Verify Jenkins Freestyle job pulls from GitHub `main` and copies `index.html` into `C:\nginx\html\` (or `C:\xampp\htdocs\`).
3. Push an update to `index.html` on GitHub -> Jenkins deploys automatically -> refresh `http://localhost` in browser to demonstrate live update!
