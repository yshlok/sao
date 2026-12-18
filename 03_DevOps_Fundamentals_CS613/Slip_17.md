# Slip 17 — Bitbucket PR Review & GitHub Chronological Commit History

---

## Q.1) Bitbucket Repository and Branch Management (`development` -> `main`, PR Review & Merge) `[13 M]`

1. Create repo on **`bitbucket.org`** (Include README: Yes) -> clone locally:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/<REPO>.git
   cd <REPO>
   ```
2. Create `development` branch, add file, commit, and push:
   ```powershell
   git checkout -b development
   echo "Development work" > app.txt
   git add app.txt
   git commit -m "Added app.txt in development branch"
   git push -u origin development
   ```
3. On Bitbucket -> **Pull requests > Create pull request** (`development` -> `main`) -> assign reviewer -> add comment -> click **Merge**.

---

## Q.2) Push project to GitHub, perform operations, and display chronological commit history `[13 M]`

1. Create an empty repo on **`github.com`** (no README) -> copy HTTPS URL.
2. Locally:
   ```powershell
   mkdir GitHubDemo
   cd GitHubDemo
   git init
   echo "First line" > file.txt
   git add file.txt
   git commit -m "First commit"

   echo "Second line" >> file.txt
   git add file.txt
   git commit -m "Second commit"

   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/GitHubDemo.git
   git push -u origin main
   ```
3. Display chronological history of commits (oldest to newest):
   ```powershell
   git log --reverse --oneline
   ```
