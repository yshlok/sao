# Slip 14 — Bitbucket Access Controls & Jenkins CI/CD with Local HTTP Server

---

## Q.1) Bitbucket Repository Management (README, Read->Write Access Controls, `feature/update-readme`) `[13 M]`

### Task 1: Create, Clone, and Push `README.md`
1. On **`bitbucket.org`** -> **Create > Repository** (name: `bb-access-demo`, description: `DevOps Bitbucket Access Control Demo`, Include README: No) -> **Create repository**.
2. Clone and push `README.md`:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/bb-access-demo.git
   cd bb-access-demo
   echo "# Bitbucket Access Control Demo" > README.md
   git add README.md
   git commit -m "Initial commit: added README.md"
   git branch -M main
   git push -u origin main
   ```

### Task 2: Setting Up Access Controls (Read -> Write)
1. In your Bitbucket repository, click **Repository settings** (left sidebar) -> **Repository permissions** (or **User and group access**).
2. Click **Add users or groups** -> enter a friend's/secondary email -> select permission **Read** -> click **Add**. *(Verify they can view/clone, not push.)*
3. Change that collaborator's dropdown from **Read** to **Write** -> Save. *(They can now push commits!)*
4. Document the access control change locally in `access_control.md` and push:
   ```powershell
   echo "# Access Control Log" > access_control.md
   echo "- Invited collaborator with Read access." >> access_control.md
   echo "- Upgraded collaborator access from Read to Write." >> access_control.md
   git add access_control.md
   git commit -m "Documented collaborator Read to Write access change"
   git push origin main
   ```

### Task 3: Branch `feature/update-readme` and Pull Request
1. Create branch, update `README.md`, commit, and push:
   ```powershell
   git checkout -b feature/update-readme
   echo "Updated README on feature branch." >> README.md
   git add README.md
   git commit -m "Updated README.md"
   git push -u origin feature/update-readme
   ```
2. On Bitbucket -> **Pull requests** -> **Create pull request** (`feature/update-readme` -> `main`) -> review diff -> click **Merge**.

---

## Q.2) Applying CI/CD Principles Using Jenkins, Git, and Local HTTP Server (Nginx/Apache) `[13 M]`

1. Push `index.html` to a GitHub repository (`main` branch).
2. Start local Nginx (`C:\nginx\nginx.exe`) or Apache/XAMPP (`C:\xampp\htdocs\`).
3. In Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **Source Code Management -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** check **GitHub hook trigger for GITScm polling** (with `ngrok` webhook) or **Poll SCM** (`* * * * *`).
   - **Build Steps -> Execute Windows batch command:** `xcopy /Y index.html "C:\nginx\html\"`
4. Push an update to `index.html` -> Jenkins deploys automatically -> refresh `http://localhost` to verify!
