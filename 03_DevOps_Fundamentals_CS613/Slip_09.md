# Slip 09 — Bitbucket PR Workflow & Maven Dependency Management Explained

---

## Q.1) Implement Bitbucket Operations Using Git (`example.txt`, `feature` branch, PR, Review & Merge) `[13 M]`

### Task 1: Create Repository on Bitbucket and Clone Locally
1. Log in to **`bitbucket.org`** -> **Create > Repository** (`bb-task`, Include README: Yes) -> **Create repository**.
2. Click **Clone** -> copy HTTPS URL -> run in PowerShell:
   ```powershell
   git clone https://bitbucket.org/<USERNAME>/bb-task.git
   cd bb-task
   ```

### Task 2: Create `example.txt`, Add, Commit, and Create Branch `feature`
```powershell
git checkout -b feature
echo "Hello from Bitbucket feature branch" > example.txt
git status
git add example.txt
git commit -m "Add example.txt on feature branch"
```

### Task 3: Push `feature`, Create Pull Request, Review, and Merge
1. Push `feature` branch:
   ```powershell
   git push -u origin feature
   ```
2. On **`bitbucket.org`** -> **Pull requests** -> **Create pull request**:
   - Source: `feature` -> Destination: `main`.
   - Title: `Add example.txt` -> Description: `Adds example.txt from feature branch` -> click **Create pull request**.
3. **Review and Merge:**
   - Open the PR -> inspect the file diff -> write a comment (e.g., `"Reviewed and verified"` -> Save).
   - Click **Merge** (top right) -> confirm merge.
4. Sync locally:
   ```powershell
   git checkout main
   git pull origin main
   ```

---

## Q.2) Explain how to set up and manage dependencies in a Maven project (`pom.xml`, compile, test, JAR) `[13 M]`

### 1. Maven Project Setup & Directory Structure
- Install JDK and Apache Maven (`mvn -version` verifies setup).
- Standard Maven layout:
  - `pom.xml` — Project configuration file at project root
  - `src/main/java/` — Application Java source code
  - `src/test/java/` — JUnit test classes
  - `target/` — Compiled `.class` files and packaged `.jar` output

### 2. Structure of `pom.xml` (Project Object Model)
- `<project>` — Root XML tag.
- `<modelVersion>4.0.0</modelVersion>` — POM schema version.
- **Coordinates (GAV):** `<groupId>` (company/package), `<artifactId>` (project name), `<version>` (e.g. `1.0-SNAPSHOT`).
- `<properties>` — Compiler Java version (`maven.compiler.source` and `maven.compiler.target`).
- `<dependencies>` — Container for all external libraries.

### 3. Adding & Managing Dependencies
- Inside `<dependencies>`, add a `<dependency>` block with the library's `groupId`, `artifactId`, and `version` from **Maven Central**:
  ```xml
  <dependencies>
      <dependency>
          <groupId>org.apache.commons</groupId>
          <artifactId>commons-lang3</artifactId>
          <version>3.14.0</version>
      </dependency>
      <dependency>
          <groupId>junit</groupId>
          <artifactId>junit</artifactId>
          <version>4.13.2</version>
          <scope>test</scope>
      </dependency>
  </dependencies>
  ```
- Maven automatically downloads the JARs and any transitive (nested) dependencies into the local `.m2` cache.

### 4. Build Automation Lifecycle
- **`mvn compile`** — Compiles Java files in `src/main/java` into `target/classes`.
- **`mvn test`** — Compiles and runs JUnit tests in `src/test/java` using the Surefire plugin.
- **`mvn package`** — Runs compile + test, then packages everything into an executable/distributable JAR file in `target/<artifactId>-<version>.jar`.
