# Slip 16 — Maven Java Project & Jenkins CI/CD with Local HTTP Server

---

## Q.1) Create a simple Java project using Maven, add dependencies, configure `pom.xml`, and compile `[13 M]`

1. Verify Maven: `mvn -version`
2. Open/copy **`Sample_Projects\MavenDemo`** (or run `mvn archetype:generate -DgroupId=com.demo -DartifactId=MavenDemo -DarchetypeArtifactId=maven-archetype-quickstart -DinteractiveMode=false`).
3. Ensure `pom.xml` includes dependencies (`commons-lang3` and `junit`) inside `<dependencies>...</dependencies>`.
4. Compile using Maven:
   ```powershell
   mvn compile
   ```
5. Optionally verify tests and JAR packaging:
   ```powershell
   mvn test
   mvn package
   ```

---

## Q.2) Applying CI/CD Principles Using Jenkins, Git, and Local HTTP Server (Nginx/Apache) `[13 M]`

1. Create `index.html` and push to a GitHub repo (`main` branch).
2. Start local HTTP server (Nginx at `C:\nginx` or Apache in XAMPP).
3. In Jenkins (`http://localhost:8080`) -> **New Item > Freestyle project**:
   - **SCM -> Git:** GitHub Repo URL, Branch `*/main`.
   - **Triggers:** `GitHub hook trigger for GITScm polling` (with `ngrok http 8080` webhook) or `Poll SCM` (`* * * * *`).
   - **Build Step -> Execute Windows batch command:**
     ```bat
     xcopy /Y index.html "C:\nginx\html\"
     ```
4. Edit `index.html`, commit, and push -> verify Jenkins runs automatically and refreshes `http://localhost`!
