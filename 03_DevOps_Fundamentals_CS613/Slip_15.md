# Slip 15 — Bitbucket `development` PR Review & Local Git Staging/Commit

---

## Q.1) Bitbucket Repository and Branch Management (`development` -> `main`, PR Review & Merge) `[13 M]`

### Task 1: Repository Setup and Branching
1. Create repo on **`bitbucket.org`** (Include README: Yes) -> click **Clone** -> copy HTTPS URL.
2. Locally:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/<REPO>.git
   cd <REPO>
   git checkout -b development
   echo "Development code file" > dev.txt
   git add dev.txt
   git commit -m "Added dev.txt on development branch"
   git push -u origin development
   ```

### Task 2: Pull Request and Code Review
1. On **`bitbucket.org`** -> **Pull requests** -> **Create pull request**.
2. Source: `development` -> Destination: `main` -> assign reviewer (self-review) -> **Create pull request**.
3. Open the PR, add a comment on the changes (`"Verified dev.txt"` -> **Save**), and click **Merge**.

---

## Q.2) Simple Project + Local Git Repository, Staging Area, and Descriptive Commit `[13 M]`

1. Create a folder and a simple program file:
   ```powershell
   mkdir SimpleGitProject
   cd SimpleGitProject
   echo "print('Hello DevOps')" > main.py
   ```
2. Initialize Git, check status, stage, and commit with a descriptive message:
   ```powershell
   git init
   git status
   git add main.py
   git status
   git commit -m "Initial commit: created main.py greeting program"
   git log --oneline
   ```
