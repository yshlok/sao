# Slip 05 — Bitbucket & GitHub Branch/Merge Workflows

---

## Q.1) Push simple project to Bitbucket, create new branch, merge into `main`, display chronological commits `[13 M]`

### Step-by-Step Instructions (Bitbucket + Windows 10)
1. **Create Workspace & Repository on Bitbucket:**
   - Open **`bitbucket.org`** and sign in. If it shows "Welcome to Bitbucket Cloud", click **Create a workspace** first.
   - Click **Create** (top blue `+` button) -> **Repository**.
   - Select Project (or create one), enter Repository name (e.g. `bb-demo`), **Include a README: Yes** -> click **Create repository**.
   - Click **Clone** (top right) -> copy the HTTPS URL (`https://bitbucket.org/<WORKSPACE>/bb-demo.git`).
2. **Clone locally (when asked for password, use your Atlassian API Token with Bitbucket read+write scopes from `id.atlassian.com/manage-profile/security/api-tokens`!):**
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/bb-demo.git
   cd bb-demo
   ```
3. **Create a new branch, add a file, commit, and push:**
   ```powershell
   git checkout -b feature
   echo "Hello Bitbucket" > example.txt
   git add example.txt
   git commit -m "Added example.txt on feature branch"
   git push -u origin feature
   ```
4. **Merge `feature` into `main` and push:**
   ```powershell
   git checkout main
   git merge feature
   git push origin main
   ```
5. **Display chronological commit history:**
   ```powershell
   git log --reverse --oneline
   ```

---

## Q.2) Push to GitHub, create branch, merge into `main`, display chronological commits, and Pull changes locally `[13 M]`

1. **Create a repo on GitHub** (with **Add a README file** turned ON) -> copy HTTPS URL.
2. **Clone locally:**
   ```powershell
   git clone https://github.com/<YOUR_USERNAME>/<REPO>.git
   cd <REPO>
   ```
3. **Create branch `feature`, add file, commit, and push `feature`:**
   ```powershell
   git checkout -b feature
   echo "Hello GitHub" > demo.txt
   git add demo.txt
   git commit -m "Added demo.txt"
   git push -u origin feature
   ```
4. **Merge on GitHub via Pull Request (or locally):**
   - On GitHub repo page -> click green **Compare & pull request** -> **Create pull request** -> **Merge pull request** -> **Confirm merge**.
5. **Pull merged changes back to your local machine and check chronological log:**
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```
