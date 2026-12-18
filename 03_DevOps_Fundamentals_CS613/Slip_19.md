# Slip 19 — GitHub `project.md` Management & Branch/Merge Chronological History

---

## Q.1) Git and GitHub Repository Management (`project.md` + `feature-branch` -> `main`) `[13 M]`

1. Create an empty repo on **`github.com`** (`Repo1`, no README) -> copy HTTPS URL.
2. **Task 1 (Initial Commit):**
   ```powershell
   mkdir Repo1
   cd Repo1
   git init
   echo "# Hypothetical Project" > project.md
   git add project.md
   git commit -m "Initial commit: added project.md"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/Repo1.git
   git push -u origin main
   ```
3. **Task 2 (Branching & Merging):**
   ```powershell
   git checkout -b feature-branch
   echo "Added new feature notes" >> project.md
   git add project.md
   git commit -m "Updated project.md in feature-branch"

   git checkout main
   git merge feature-branch
   git push origin main
   ```

---

## Q.2) Push project to GitHub, create branch, merge into `main`, display chronological commit history `[13 M]`

1. Create a second empty repo on **`github.com`** (`Repo2`, no README) -> copy HTTPS URL.
2. Push initial commit, branch, merge, and view chronological history:
   ```powershell
   mkdir Repo2
   cd Repo2
   git init
   echo "Main line" > app.txt
   git add app.txt
   git commit -m "Initial commit on main"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/Repo2.git
   git push -u origin main

   git checkout -b feature
   echo "Feature line" >> app.txt
   git add app.txt
   git commit -m "Added feature line"

   git checkout main
   git merge feature
   git push origin main
   git log --reverse --oneline
   ```
