# Slip 21 — Bitbucket Separate Branch Merge & Jenkins CI with Git

---

## Q.1) Create a new file on a separate branch, make changes, and merge into `main` using Bitbucket interface `[13 M]`

1. Create repo on **`bitbucket.org`** (Include README: Yes) -> click **Clone** -> copy HTTPS URL.
2. Clone, create branch, add file, modify it, and push:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/<REPO>.git
   cd <REPO>
   git checkout -b feature
   echo "Line 1" > example.txt
   git add example.txt
   git commit -m "Added example.txt"

   echo "Line 2: Modified" >> example.txt
   git add example.txt
   git commit -m "Modified example.txt"
   git push -u origin feature
   ```
3. On Bitbucket web UI -> **Pull requests > Create pull request** (`feature` -> `main`) -> **Create pull request** -> click **Merge**.
4. Locally pull changes:
   ```powershell
   git checkout main
   git pull origin main
   ```

---

## Q.2) Applying CI Principles to Web Development Using Jenkins and Git `[13 M]`

1. Push `index.html` to a GitHub repo (`main` branch).
2. Open Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **Source Code Management -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** `Poll SCM` (`* * * * *`) or `GitHub hook trigger for GITScm polling`.
   - **Build Steps -> Execute Windows batch command:** `xcopy /Y index.html "C:\nginx\html\"`
3. Push an update to `index.html` -> Jenkins automatically builds and deploys!
