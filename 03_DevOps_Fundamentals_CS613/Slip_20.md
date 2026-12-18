# Slip 20 — Jenkins CI with Git & GitHub Branch/Merge/Pull

---

## Q.1) Applying CI Principles to Web Development Using Jenkins and Git `[13 M]`

1. Create `index.html`, commit, and push to GitHub `main`.
2. Open Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **Source Code Management -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** check **Poll SCM** (`* * * * *`) or **GitHub hook trigger for GITScm polling**.
   - **Build Steps -> Execute Windows batch command:** `xcopy /Y index.html "C:\nginx\html\"`
3. Edit `index.html`, commit, and push -> show Jenkins automatically triggering build!

---

## Q.2) Push to GitHub, create branch, merge into `main`, chronological history, and Pull changes locally `[13 M]`

1. Create repo on **`github.com`** (with **Add a README file** ON) -> copy HTTPS URL.
2. Clone, branch, commit, and push branch:
   ```powershell
   git clone https://github.com/<YOUR_USERNAME>/<REPO>.git
   cd <REPO>
   git checkout -b feature
   echo "Feature change" > feature.txt
   git add feature.txt
   git commit -m "Added feature.txt"
   git push -u origin feature
   ```
3. On GitHub web page -> **Compare & pull request** -> **Create pull request** -> **Merge pull request** -> **Confirm merge**.
4. Pull merged changes to local machine and display chronological history:
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```
