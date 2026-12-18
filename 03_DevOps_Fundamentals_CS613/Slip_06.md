# Slip 06 — GitLab & Bitbucket Branch/Merge/Pull Workflows

---

## Q.1) GitLab: Push project, create branch, merge into `main`, chronological history, and Pull locally `[13 M]`

### Step-by-Step Instructions (GitLab + Windows 10)
1. **Create a New Project on GitLab:**
   - Open **`gitlab.com`** and sign in.
   - Click **New project** (or `+` icon -> **New project/repository**) -> **Create blank project**.
   - Project name: `gitlab-demo`, Visibility: **Public**, keep **Initialize repository with a README** checked -> click **Create project**.
   - Click blue **Code** button -> copy **Clone with HTTPS** URL (`https://gitlab.com/<USERNAME>/gitlab-demo.git`).
2. **Clone locally:**
   ```powershell
   git clone https://gitlab.com/<USERNAME>/gitlab-demo.git
   cd gitlab-demo
   ```
3. **Create branch `feature`, add file, commit, and push:**
   ```powershell
   git checkout -b feature
   echo "Hello from GitLab" > example.txt
   git add example.txt
   git commit -m "Added example.txt on feature branch"
   git push -u origin feature
   ```
4. **Merge via GitLab Merge Request (UI):**
   - Refresh your GitLab project page -> click **Create merge request** (banner at top) -> click **Create merge request** -> click **Merge**.
5. **Pull changes locally & show chronological history:**
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```

---

## Q.2) Bitbucket: Push project, create branch, merge into `main`, chronological history, and Pull locally `[13 M]`

1. Open **`bitbucket.org`** -> **Create > Repository** (`bb-demo`, Include README: Yes) -> click **Clone** -> copy HTTPS URL.
2. **Clone, branch, commit, and push:**
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/bb-demo.git
   cd bb-demo
   git checkout -b feature
   echo "Hello from Bitbucket" > example.txt
   git add example.txt
   git commit -m "Added example.txt on feature branch"
   git push -u origin feature
   ```
3. **Merge via Bitbucket Pull Request (UI):**
   - Open Bitbucket repo -> **Pull requests** -> **Create pull request**.
   - Source: `feature` -> Destination: `main` -> **Create pull request** -> click **Merge**.
4. **Pull changes locally & show chronological history:**
   ```powershell
   git checkout main
   git pull origin main
   git log --reverse --oneline
   ```
