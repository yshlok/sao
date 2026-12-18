# Slip 18 — Jenkins CI with Git & GitHub `project.md` Management

---

## Q.1) Applying CI Principles to Web Development Using Jenkins and Git `[13 M]`

1. Create `index.html` inside `WebCI` folder, initialize Git, commit, and push to GitHub `main`.
2. Open Jenkins (**`http://localhost:8080`**) -> **New Item > Freestyle project**:
   - **Source Code Management -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** check **Poll SCM** (`* * * * *`) or **GitHub hook trigger for GITScm polling**.
   - **Build Steps -> Execute Windows batch command:**
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
   - Click **Save** -> **Build Now**.
3. Push a new change to `index.html` on GitHub -> verify Jenkins automatically builds!

---

## Q.2) Git and GitHub Repository Management (`project.md` + `feature-branch` -> `main`) `[13 M]`

1. Create empty repo on **`github.com`** (no README) -> copy HTTPS URL.
2. **Task 1 (Initial Commit):**
   ```powershell
   mkdir ProjectRepo
   cd ProjectRepo
   git init
   echo "# My Project" > project.md
   git add project.md
   git commit -m "Initial commit: added project.md"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/ProjectRepo.git
   git push -u origin main
   ```
3. **Task 2 (Branching & Merging):**
   ```powershell
   git checkout -b feature-branch
   echo "Feature updates added" >> project.md
   git add project.md
   git commit -m "Updated project.md in feature-branch"

   git checkout main
   git merge feature-branch
   git push origin main
   ```
4. Refresh GitHub repo to verify the merged `project.md` appears on `main`.
