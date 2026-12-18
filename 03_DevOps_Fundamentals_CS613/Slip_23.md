# Slip 23 — Jenkins CI with Git & GitHub Chronological Commit History

---

## Q.1) Applying CI Principles to Web Development Using Jenkins and Git `[13 M]`

1. Create `index.html`, commit, and push to a GitHub repo (`main` branch).
2. In Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **Source Code Management -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** `Poll SCM` (`* * * * *`) or `GitHub hook trigger for GITScm polling`.
   - **Build Steps -> Execute Windows batch command:** `xcopy /Y index.html "C:\nginx\html\"`
   - Click **Save** -> **Build Now**.
3. Push an edit to `index.html` -> Jenkins runs build automatically.

---

## Q.2) Push project to GitHub, perform operations, and display chronological commit history `[13 M]`

1. Create empty repo on **`github.com`** (no README) -> copy HTTPS URL.
2. Locally:
   ```powershell
   mkdir GitDemo23
   cd GitDemo23
   git init
   echo "V1" > readme.txt
   git add readme.txt
   git commit -m "First commit: added readme.txt"

   echo "V2" >> readme.txt
   git add readme.txt
   git commit -m "Second commit: updated readme.txt"

   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/GitDemo23.git
   git push -u origin main
   ```
3. Display chronological commit history (oldest to newest):
   ```powershell
   git log --reverse --oneline
   ```
