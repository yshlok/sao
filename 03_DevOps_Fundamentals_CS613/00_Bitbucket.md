# Master Bitbucket Guide (Covers Slips 05, 06, 08, 09, 13, 14, 15, 17, 21)

Every Bitbucket slip uses the **same core flow**, with tiny slip-specific extras noted below!

> **CRITICAL Before Exam (Updated 2026 Bitbucket Flow):**
> 1. **On a fresh lab PC**, set your Git name & email once before any `git commit`:
>    ```powershell
>    git config --global user.name "Your Name"
>    git config --global user.email "your_email@gmail.com"
>    ```
> 2. **Create a Workspace first:** On Bitbucket's welcome screen, click the blue **Create a workspace** button (otherwise you won't see the Create Repository button!).
> 3. **Create an API Token (App Passwords are retired):**
>    - Go to **`https://id.atlassian.com/manage-profile/security/api-tokens`** (or click the **Atlassian account** link in Bitbucket **Account settings** -> **Security** tab -> **Create and manage API tokens**).
>    - Click **Create API token with scopes** -> enter a name & expiry -> select **Bitbucket** -> **Next**.
>    - Check **`read:repository:bitbucket`** AND **`write:repository:bitbucket`** -> **Create token** -> copy & save it!
>    - When `git clone` / `git push` asks for username & password, enter your **Bitbucket username** (e.g. `yadavshlok37`) and paste that **API token** as the password.
>    *(If `git push` fails with an old student's account on a shared lab PC: open Windows **Credential Manager -> Windows Credentials** and remove old `git:https://bitbucket.org` entries.)*

---

## Step 1: Create Repository on Bitbucket & Clone
1. Inside your Workspace on **`bitbucket.org`** -> click **Create** (top blue `+` button) -> **Repository**.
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
