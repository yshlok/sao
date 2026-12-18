# Master Git & GitHub Guide (Covers Slips 01, 02, 03, 04, 05, 10, 11, 15, 17, 18, 19, 20, 23)

All Git & GitHub slips share **2 simple workflows**: Local Git commands + GitHub Branch/Merge/Pull.

---

## Step 0: Run ONCE on a Fresh Lab PC (Required Before `git commit`)
```powershell
git config --global user.name "Your Name"
git config --global user.email "your_email@gmail.com"
git config --global init.defaultBranch main
```
*(If `git push` shows another student's username error: open Windows **Start -> Credential Manager -> Windows Credentials** and delete old `git:https://github.com` entries.)*

---

## Part A: Local Git Basics (Covers Slips 01, 04, 15)
1. Create a folder & sample file:
   ```powershell
   mkdir GitDemo
   cd GitDemo
   echo "print('Hello DevOps')" > app.py
   ```
2. Initialize Git, check status, stage, and commit:
   ```powershell
   git init
   git status
   git add app.py
   git status
   git commit -m "Initial commit: added app.py"
   ```
3. Modify the file, view `diff` (working directory vs last commit), stage, and commit again:
   ```powershell
   echo "print('Updated')" >> app.py
   git status
   git diff
   git add app.py
   git commit -m "Updated app.py with second line"
   ```
4. View log & **chronological history** (oldest to newest):
   ```powershell
   git log
   git log --reverse --oneline
   ```

---

## Part B: GitHub Branch, Merge, Pull & History (Covers Slips 02, 03, 05, 10, 11, 17, 18, 19, 20, 23)

> **Filename note:** Slips 10, 11, 18, 19 ask for **`project.md`** and branch **`feature-branch`**. Other slips use any file (e.g., `app.txt`) and branch `feature`.

1. **Create an empty repo on `github.com`:**
   - Click **`+` -> New repository** -> enter name -> **Public** -> leave README **unchecked** -> **Create repository**.
   - Copy the HTTPS URL (`https://github.com/<USERNAME>/<REPO>.git`).
2. **Initial commit & push to `main`:**
   ```powershell
   mkdir MyProject
   cd MyProject
   git init
   echo "# My Project" > project.md
   git add project.md
   git commit -m "Initial commit: added project.md"
   git branch -M main
   git remote add origin https://github.com/<USERNAME>/<REPO>.git
   git push -u origin main
   ```
   *(If `git push` asks for password, paste your GitHub Personal Access Token!)*
3. **Create branch, edit file, commit & push branch:**
   ```powershell
   git checkout -b feature-branch
   echo "New feature update" >> project.md
   git add project.md
   git commit -m "Updated project.md in feature-branch"
   git push -u origin feature-branch
   ```
4. **Merge into `main` (Pick whichever your slip asks):**
   - **Option 1 — CLI merge (Slips 03, 10, 11, 18, 19):**
     ```powershell
     git checkout main
     git merge feature-branch
     git push origin main
     ```
   - **Option 2 — GitHub PR + Pull locally (Slips 05, 20):**
     - On GitHub repo page -> **Compare & pull request** -> **Create pull request** -> **Merge pull request** -> **Confirm merge**.
     - Back in PowerShell:
       ```powershell
       git checkout main
       git pull origin main
       ```
5. **Show chronological history of commits:**
   ```powershell
   git log --reverse --oneline
   ```
