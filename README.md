# CS-613-MJP: DevOps Fundamentals — Complete Exam, Setup & Viva Guide

**Duration:** 3 Hours | **Marks:** 30 (`Q1 = 13`, `Q2 = 13`, `Viva = 4`) | **OS:** Windows 10

> **Master Simplified Guides (1 File Covers Every Slip of That Topic!):**
> - [`00_Git_and_GitHub.md`](03_DevOps_Fundamentals_CS613/00_Git_and_GitHub.md) (Slips 1–5, 10–11, 15, 17–20, 23)
> - [`00_GitLab.md`](03_DevOps_Fundamentals_CS613/00_GitLab.md) (Slips 6, 7, 25)
> - [`00_Bitbucket.md`](03_DevOps_Fundamentals_CS613/00_Bitbucket.md) (Slips 5, 6, 8, 9, 13, 14, 15, 17, 21)
> - [`00_Maven.md`](03_DevOps_Fundamentals_CS613/00_Maven.md) (Slips 1, 4, 9, 16, 22)
> - [`00_Docker.md`](03_DevOps_Fundamentals_CS613/00_Docker.md) (Slips 2, 10, 11, 12, 22)
> - [`00_Jenkins_CICD.md`](03_DevOps_Fundamentals_CS613/00_Jenkins_CICD.md) (Slips 3, 7, 8, 12–14, 16, 18, 20–21, 23–25)
>
> Individual slip files (`Slip_01.md` to `Slip_25.md`) and [`Sample_Projects/`](03_DevOps_Fundamentals_CS613/Sample_Projects/) are also inside [`03_DevOps_Fundamentals_CS613/`](03_DevOps_Fundamentals_CS613/).

---

## 1. Accounts & Tokens to Create BEFORE the Practical Exam

Because you will log in on a **college lab Windows 10 PC**, create these accounts **before going to the exam** and save your usernames + tokens somewhere easy to access (e.g., email/phone/private note):

| # | Platform | Why You Need It | Token / Password Rule on Windows 10 |
|---|---|---|---|
| 1 | **GitHub** (`github.com`) | GitHub slips + Jenkins CI/CD + Webhooks | **Personal Access Token (PAT):** Profile -> **Settings > Developer settings > Personal access tokens > Tokens (classic) > Generate new token** -> check **`repo`** -> copy token (`ghp_...`). Needed if `git push` or Jenkins asks for password. |
| 2 | **GitLab** (`gitlab.com`) | Slips 6, 7, 25 | You can sign up with email or GitHub. If `git push` asks for password: User avatar -> **Edit profile > Access Tokens > Add new token** -> check `read_repository`, `write_repository`. |
| 3 | **Bitbucket** (`bitbucket.org`) | Slips 5, 6, 8, 9, 13, 14, 15, 17, 21 | First click blue **Create a workspace** button on Bitbucket home! **Important:** Bitbucket retired old App Passwords — create an **Atlassian API token with scopes** at `id.atlassian.com/manage-profile/security/api-tokens` -> **Create API token with scopes** -> choose **Bitbucket** -> check `read:repository:bitbucket` & `write:repository:bitbucket`. Use your Bitbucket username + that token as password for `git clone`/`push`. |
| 4 | **ngrok** (`ngrok.com`) | Slips 7, 8, 13, 24, 25 (GitHub Webhook -> local Jenkins) | Free signup -> copy your authtoken (`ngrok config add-authtoken <TOKEN>`). Used to expose `localhost:8080` to GitHub. |
| 5 | **Docker Hub** (`hub.docker.com`) | Optional (Slips 2, 10, 11, 12, 22) | Useful if Docker Desktop asks you to sign in before pulling `nginx:alpine` or `httpd:2.4`. |

*(Also check if you have a **secondary email** or classmate's Bitbucket email ready for **Slip 14**, which asks you to invite a collaborator with Read/Write access!)*

---

## 2. What to Perform BEFORE Going to Practical (90-Min Practice Plan)

Even though all 25 slips look long, **there are only 7 workflows**. Practice each one **once** before the exam in this exact order:

1. **Drill 1 — Git Local Basics (10 min):** `git init`, `git status`, `git diff`, `git add`, `git commit -m "..."`, `git log --reverse --oneline` *(Covers Slips 1, 4, 15)*.
2. **Drill 2 — GitHub Branch, PR & Pull (10 min):** Create repo on GitHub -> clone -> `git checkout -b feature` -> push -> Create & Merge Pull Request in browser -> `git checkout main` -> `git pull origin main` *(Covers Slips 2, 3, 5, 10, 11, 17, 18, 19, 20, 23)*.
3. **Drill 3 — GitLab First-Time Setup (15 min):** Log into `gitlab.com` -> **New project > Create blank project** -> clone -> `git checkout -b feature` -> push -> **Create merge request > Merge** in GitLab UI -> `git pull origin main` *(Covers Slips 6, 7, 25)*.
4. **Drill 4 — Bitbucket First-Time Setup (15 min):** Log into `bitbucket.org` -> **Create > Repository** -> clone -> `git checkout -b development` -> push -> **Pull requests > Create pull request** -> add reviewer/comment -> **Merge** -> also practice **Repository settings > Repository permissions** (Read -> Write) for Slip 14! *(Covers Slips 5, 6, 8, 9, 13, 14, 15, 17, 21)*.
5. **Drill 5 — Maven Java Build (10 min):** Copy `Sample_Projects/MavenDemo` -> run `mvn -version`, `mvn compile`, `mvn test`, `mvn package` -> verify `.jar` inside `target/` *(Covers Slips 1, 4, 9, 16, 22)*.
6. **Drill 6 — Docker Web App (10 min):** Start Docker Desktop -> copy `Sample_Projects/DockerHTML` -> run `docker build -t my-app:v1 .` -> `docker run -d --name web1 -p 8080:80 my-app:v1` -> open `http://localhost:8080` -> `docker stop web1` -> `docker rm web1` *(Covers Slips 2, 10, 11, 12, 22)*.
7. **Drill 7 — Jenkins CI/CD + Nginx + Webhook (20 min):** Start Jenkins (`http://localhost:8080`) + Nginx -> create Freestyle job -> SCM: Git (`*/main`) -> Build step: Execute Windows batch command (`xcopy /Y index.html "C:\nginx\html\"`) -> run `ngrok http 8080` -> add GitHub Webhook (`https://<ngrok>/github-webhook/`, `application/json`, push event) -> push edit to GitHub and watch auto-deploy! *(Covers Slips 3, 7, 8, 12, 13, 14, 16, 18, 20, 21, 23, 24, 25)*.

---

## 3. Common Mistakes & Exam-Day Traps (Read This!)

1. **`Dockerfile.txt` Trap:** Windows Notepad adds `.txt` by default. Always save as `"All Files"` named `Dockerfile`, or verify in PowerShell with `dir` that its name is `Dockerfile` (not `Dockerfile.txt`).
2. **Jenkins `*/master` vs `*/main`:** Jenkins defaults Branch Specifier to `*/master`, while modern GitHub uses `main`. Always change it to **`*/main`**!
3. **Jenkins Port `8080` Clash with Docker:** Jenkins runs on `localhost:8080`! So if you run a Docker container *alongside* Jenkins (like Slip 7/13/24), map Docker to **`-p 8081:80`** (not `8080:80`), otherwise port 8080 will fail!
4. **Git Chronological History (`--reverse`):** Plain `git log` shows newest commits first. When a slip asks for **chronological history** (oldest to newest), run:
   ```powershell
   git log --reverse --oneline
   ```
5. **Webhook URL Trailing Slash:** GitHub webhook URL for Jenkins MUST end with `/github-webhook/` (including the final `/`), with Content type **`application/json`**.
6. **Jenkins "Execute shell" vs Windows 10:** Many slips say `"Jenkins Execute shell"`. On Windows 10 Jenkins, select **Execute Windows batch command** (and use `xcopy /Y index.html "C:\nginx\html\"` or `docker ...` commands).

---

## 4. Quick Command Reference

### Git (Local + Remote)

**Step 0 — Run ONCE on a fresh/shared lab PC (before your first `git commit`):**
```powershell
git config --global user.name "Your Name"
git config --global user.email "your_email@gmail.com"
git config --global init.defaultBranch main
```
*(If `git push` says permission denied to some previous student's account: open Windows **Start -> Credential Manager -> Windows Credentials** and remove old `git:https://...` entries.)*

```powershell
git init
git status
git diff
git add <file>                     # or: git add .
git commit -m "Descriptive message"
git branch -M main
git remote add origin <URL>
git push -u origin main

git checkout -b feature            # create + switch to new branch
git push -u origin feature
git checkout main
git merge feature                  # merge locally
git pull origin main               # pull remote PR/MR merge
git log --reverse --oneline        # chronological commit history
```

### Maven
```powershell
mvn -version
mvn compile      # compiles src/main/java -> target/classes
mvn test         # runs JUnit tests in src/test/java
mvn package      # creates target/<artifactId>-<version>.jar
```

### Docker
```powershell
docker --version
docker build -t my-app:v1 .
docker images
docker run -d --name web1 -p 8080:80 my-app:v1
docker ps
docker stop web1
docker rm web1
docker rmi my-app:v1
```

---

## 5. All 25 Slips Quick Lookup

| Slip | Q.1 (13 M) | Q.2 (13 M) | File |
|---|---|---|---|
| **01** | Local Git init, stage, descriptive commit | Maven Java project, dependencies, `pom.xml`, `compile` | [Slip_01.md](03_DevOps_Fundamentals_CS613/Slip_01.md) |
| **02** | Docker Nginx + HTML (`8080:80`), stop & remove | GitHub push + chronological commits | [Slip_02.md](03_DevOps_Fundamentals_CS613/Slip_02.md) |
| **03** | CI/CD with Jenkins, Git & Local HTTP Server | GitHub branch, merge into `main`, chronological log | [Slip_03.md](03_DevOps_Fundamentals_CS613/Slip_03.md) |
| **04** | Maven compile, test & JAR artifact | Git `status`, `log`, `diff`, commit, chronological log | [Slip_04.md](03_DevOps_Fundamentals_CS613/Slip_04.md) |
| **05** | Bitbucket branch, merge, chronological log | GitHub branch, merge, chronological log + `pull` | [Slip_05.md](03_DevOps_Fundamentals_CS613/Slip_05.md) |
| **06** | GitLab branch, merge, chronological log + `pull` | Bitbucket branch, merge, chronological log + `pull` | [Slip_06.md](03_DevOps_Fundamentals_CS613/Slip_06.md) |
| **07** | GitLab branch, merge, chronological log + `pull` | Jenkins CI with Webhook + Execute shell deploy | [Slip_07.md](03_DevOps_Fundamentals_CS613/Slip_07.md) |
| **08** | Bitbucket separate branch, edit file, UI merge | Outline CI/CD pipeline (Jenkins, Git, HTTP server) | [Slip_08.md](03_DevOps_Fundamentals_CS613/Slip_08.md) |
| **09** | Bitbucket clone, `example.txt`, `feature`, PR review & merge | Explain Maven `pom.xml`, dependencies & automation | [Slip_09.md](03_DevOps_Fundamentals_CS613/Slip_09.md) |
| **10** | Docker "Hello, World!" HTML on `localhost:8080` | GitHub `project.md`, `feature-branch` -> `main` | [Slip_10.md](03_DevOps_Fundamentals_CS613/Slip_10.md) |
| **11** | Containerize & deploy basic app using Docker | GitHub `project.md`, `feature-branch` -> `main` | [Slip_11.md](03_DevOps_Fundamentals_CS613/Slip_11.md) |
| **12** | CI Principles using Jenkins & Git | Containerize & deploy basic app using Docker | [Slip_12.md](03_DevOps_Fundamentals_CS613/Slip_12.md) |
| **13** | Bitbucket `development` branch + PR review/comment | Automated Deploy: Jenkins, GitHub, Artifacts, Webhook | [Slip_13.md](03_DevOps_Fundamentals_CS613/Slip_13.md) |
| **14** | Bitbucket Access Controls (Read->Write) + `feature/update-readme` | CI/CD using Jenkins, Git & Local HTTP Server | [Slip_14.md](03_DevOps_Fundamentals_CS613/Slip_14.md) |
| **15** | Bitbucket `development` branch + PR review/comment | Local Git repo, staging area & descriptive commit | [Slip_15.md](03_DevOps_Fundamentals_CS613/Slip_15.md) |
| **16** | Maven Java project, dependencies, `pom.xml`, `compile` | CI/CD using Jenkins, Git & Local HTTP Server | [Slip_16.md](03_DevOps_Fundamentals_CS613/Slip_16.md) |
| **17** | Bitbucket `development` branch + PR review/comment | GitHub push + chronological commit history | [Slip_17.md](03_DevOps_Fundamentals_CS613/Slip_17.md) |
| **18** | CI Principles using Jenkins & Git | GitHub `project.md`, `feature-branch` -> `main` | [Slip_18.md](03_DevOps_Fundamentals_CS613/Slip_18.md) |
| **19** | GitHub `project.md`, `feature-branch` -> `main` | GitHub branch, merge, chronological commit history | [Slip_19.md](03_DevOps_Fundamentals_CS613/Slip_19.md) |
| **20** | CI Principles using Jenkins & Git | GitHub branch, merge, chronological log + `pull` | [Slip_20.md](03_DevOps_Fundamentals_CS613/Slip_20.md) |
| **21** | Bitbucket separate branch, edit file, UI merge | CI Principles using Jenkins & Git | [Slip_21.md](03_DevOps_Fundamentals_CS613/Slip_21.md) |
| **22** | Maven Java project, dependencies, `pom.xml`, `compile` | Docker "Hello, World!" HTML on `localhost:8080` | [Slip_22.md](03_DevOps_Fundamentals_CS613/Slip_22.md) |
| **23** | CI Principles using Jenkins & Git | GitHub push + chronological commit history | [Slip_23.md](03_DevOps_Fundamentals_CS613/Slip_23.md) |
| **24** | Jenkins CI with Webhook + Execute shell deploy | CI/CD using Jenkins, Git & Local HTTP Server | [Slip_24.md](03_DevOps_Fundamentals_CS613/Slip_24.md) |
| **25** | GitLab branch, merge, chronological commit history | Jenkins CI with Webhook + Execute shell deploy | [Slip_25.md](03_DevOps_Fundamentals_CS613/Slip_25.md) |

---

## 6. Top 25 DevOps Viva Questions & Crisp Answers

1. **What is DevOps?** A culture and set of practices combining Software Development (Dev) and IT Operations (Ops) to deliver software faster and reliably using automation (CI/CD).
2. **What are the stages of a DevOps lifecycle?** Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor.
3. **What is Version Control (VCS)?** A system that tracks changes to files over time so you can collaborate, branch, and roll back to earlier versions.
4. **Difference between Git and GitHub / GitLab / Bitbucket?** **Git** is the local distributed version control tool installed on your PC; **GitHub, GitLab, and Bitbucket** are cloud platforms for hosting remote Git repositories with web UIs for Pull/Merge Requests.
5. **What is the Staging Area (`git add`)?** An intermediate area between your working directory and repository history where you pick exactly which changes go into the next commit.
6. **Difference between `git diff` and `git status`?** `git status` shows *which files* are untracked, modified, or staged; `git diff` shows the exact *line-by-line changes* inside modified files.
7. **Difference between `git fetch` and `git pull`?** `git fetch` only downloads new commits from the remote without modifying your files; `git pull` = `git fetch` + `git merge`.
8. **Difference between `git clone` and `git init`?** `git init` turns an existing local folder into a new Git repo; `git clone` copies an existing remote repository onto your computer.
9. **What is a Branch and why use it?** A branch is an independent line of development so you can work on a new feature without breaking the stable `main` branch.
10. **What is a Pull Request (PR) / Merge Request (MR)?** A request on GitHub/Bitbucket (PR) or GitLab (MR) asking to review and merge your feature branch changes into `main`.
11. **What is Apache Maven?** A Java build automation and dependency management tool.
12. **What is `pom.xml`?** **Project Object Model** — the XML configuration file in Maven containing project coordinates (`groupId`, `artifactId`, `version`), dependencies, and build plugins.
13. **What are `mvn compile`, `mvn test`, and `mvn package`?** `compile` compiles Java source to `.class` files; `test` runs JUnit tests; `package` bundles the project into a `.jar` (or `.war`) artifact in `target/`.
14. **Where does Maven download dependencies from and store them?** Downloads from **Maven Central Repository** and caches them locally in the user's `.m2` folder.
15. **What is Containerization?** Packaging an application along with its libraries and runtime dependencies into one lightweight, isolated unit called a container so it runs the same everywhere.
16. **Docker Image vs Docker Container?** An **Image** is a read-only template/blueprint built from a `Dockerfile`; a **Container** is a live, running instance of that image.
17. **Container vs Virtual Machine (VM)?** A VM virtualizes full hardware and runs a heavy guest OS; a Container shares the host OS kernel, making it lightweight and fast to start.
18. **What is a `Dockerfile`?** A text script of instructions (`FROM`, `COPY`, `RUN`, `CMD`) used by `docker build` to create a Docker image.
19. **Explain `-d` and `-p 8080:80` in `docker run`.** `-d` runs the container in **detached** (background) mode; `-p 8080:80` maps host port `8080` to container port `80`.
20. **What is Jenkins?** An open-source automation server used to build, test, and deploy projects automatically (CI/CD).
21. **Difference between CI and CD?** **Continuous Integration (CI)** automatically builds and tests code on every commit/push; **Continuous Delivery/Deployment (CD)** automatically deploys the tested artifact to a server or container.
22. **What is a Webhook vs SCM Polling in Jenkins?** **Poll SCM** makes Jenkins ask GitHub repeatedly on a schedule (`* * * * *`); a **Webhook** makes GitHub instantly push a notification to Jenkins (`<url>/github-webhook/`) the moment code is pushed.
23. **Why do we use `ngrok` with local Jenkins?** Because Jenkins runs on `localhost:8080` (private to your PC); `ngrok` creates a public HTTPS tunnel so GitHub on the internet can send webhooks to your local Jenkins.
24. **What is a Freestyle Project vs Pipeline in Jenkins?** A **Freestyle Project** is configured via GUI forms (SCM, Triggers, Build Steps); a **Pipeline** defines stages (`Build`, `Test`, `Deploy`) in code (`Jenkinsfile`).
25. **What are `Archive the artifacts` and `Post-build Actions` in Jenkins?** Steps that run after the build finishes — e.g., saving output files (`.jar`, `index.html`) for download or notifying GitHub of build success/failure.
