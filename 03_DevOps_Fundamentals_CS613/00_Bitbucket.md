# Master Bitbucket Guide (Covers Slips 05, 06, 08, 09, 13, 14, 15, 17, 21)

Every Bitbucket slip uses the **same core flow**, with tiny slip-specific extras noted below!

> **CRITICAL Before Exam:** Bitbucket HTTPS `git clone` / `git push` does **NOT** accept your Atlassian login password! Create an **App Password / API Token** first: Bitbucket gear/profile icon -> **Personal settings > App passwords > Create app password** (check `Repositories: Read, Write`). Save it!

---

## Step 1: Create Repository on Bitbucket & Clone
1. Open **`bitbucket.org`** -> click **Create** (top blue button) -> **Repository**.
2. Enter Repository name (e.g., `bb-demo`), **Include a README: Yes** -> click **Create repository**.
3. Click **Clone** (top right) -> copy HTTPS URL (`https://bitbucket.org/<USERNAME>/bb-demo.git`).
4. In PowerShell:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/bb-demo.git
   cd bb-demo
   ```

## Step 2: Create Branch, Add/Edit File, Commit & Push
> **Branch / file names by slip:**
> - **Slips 13, 15, 17:** branch `development`
> - **Slips 05, 06, 08, 09, 21:** branch `feature` (`example.txt` for Slip 09)
> - **Slip 14:** branch `feature/update-readme`, edit `README.md`

```powershell
git checkout -b development
echo "Hello from Bitbucket" > example.txt
git add example.txt
git commit -m "Added example.txt"
git push -u origin development
```
*(For Slips 08 & 21 which ask to make a second change on the branch: edit `example.txt`, `git add example.txt`, `git commit -m "Updated example.txt"`, then `git push -u origin <branch>`.)*

## Step 3: Pull Request, Review/Comment & Merge (Bitbucket UI)
1. On **`bitbucket.org`** -> click **Pull requests** (left sidebar) -> **Create pull request**.
2. Set **Source** = `development` (or `feature`), **Destination** = `main`.
3. *(Slips 09, 13, 15, 17)* In **Reviewers**, assign a reviewer (or yourself for self-review).
4. Click **Create pull request**.
5. *(Slips 09, 13, 15, 17)* Scroll to comments/diff, add a review comment (e.g., `"Reviewed and looks good"` -> **Save**).
6. Click **Merge** (top right) -> confirm merge.

## Step 4: Pull Locally & Show Chronological History
```powershell
git checkout main
git pull origin main
git log --reverse --oneline
```

---

## Special Extra Only for Slip 14 (Access Controls: Read -> Write)
1. In Bitbucket repo -> **Repository settings** (left sidebar) -> **Repository permissions** (or **User and group access**).
2. Click **Add users or groups** -> enter collaborator's email -> choose **Read** -> **Add**.
3. Change dropdown from **Read** to **Write** -> Save.
4. Document the change in a separate file and push:
   ```powershell
   echo "Invited collaborator with Read access, then upgraded to Write." > access_control.md
   git add access_control.md
   git commit -m "Documented access control changes"
   git push origin main
   ```
