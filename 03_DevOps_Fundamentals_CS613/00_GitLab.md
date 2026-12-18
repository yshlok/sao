# Master GitLab Guide (Covers Slips 06, 07, 25)

All 3 GitLab slips follow the **exact same single process**!

> **Before Exam:**
> 1. Sign in to **`gitlab.com`**. If `git push` asks for credentials, create a Personal Access Token: User avatar -> **Edit profile > Access Tokens > Add new token** -> check `read_repository` and `write_repository`.
> 2. **On a fresh lab PC**, set your Git name & email once before committing:
>    ```powershell
>    git config --global user.name "Your Name"
>    git config --global user.email "your_email@gmail.com"
>    ```
>    *(If `git push` fails due to a previous student's saved login: open Windows **Credential Manager -> Windows Credentials** and remove old `git:https://gitlab.com` entries.)*

---

## Step 1: Create Project on GitLab
1. Open **`gitlab.com`** -> click **New project** (or `+` -> **New project/repository**).
2. Click **Create blank project**.
3. Enter Project name (e.g., `gitlab-demo`), set Visibility Level to **Public**, keep **Initialize repository with a README** checked.
4. Click **Create project**.
5. Click blue **Code** button -> copy **Clone with HTTPS** URL (`https://gitlab.com/<USERNAME>/gitlab-demo.git`).

## Step 2: Clone, Create Branch, Add File & Push
```powershell
git clone https://gitlab.com/<USERNAME>/gitlab-demo.git
cd gitlab-demo

git checkout -b feature
echo "Hello from GitLab" > example.txt
git add example.txt
git commit -m "Added example.txt on feature branch"
git push -u origin feature
```

## Step 3: Merge `feature` into `main` via Merge Request (MR)
1. Refresh your GitLab project page in the browser -> click **Create merge request** (blue banner at top, or go to **Code > Merge requests > New merge request**).
2. Verify Source branch = `feature`, Target branch = `main`.
3. Click **Create merge request** -> click **Merge**.

*(Alternative local CLI merge if needed: `git checkout main` -> `git merge feature` -> `git push origin main`.)*

## Step 4: Pull Changes Locally & Display Chronological History
```powershell
git checkout main
git pull origin main
git log --reverse --oneline
```

> **Show Examiner:** GitLab repo page showing merged `example.txt` on `main`, Merge Request marked **Merged**, and `git log --reverse --oneline` in PowerShell.
