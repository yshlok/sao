# Slip 04 — Maven Build Lifecycle (Compile, Test, JAR) & Git Commands

---

## Q.1) Configure Maven to compile code, run tests, and generate artifacts like JAR files `[13 M]`

### Step-by-Step Instructions (Windows 10 PowerShell — Starts on Desktop)
1. **Create `Desktop\MavenDemo` with `pom.xml`, `App.java`, and `AppTest.java` (see full paste in [`00_Maven.md`](00_Maven.md), or copy `Sample_Projects\MavenDemo` to Desktop).**
   ```powershell
   cd $HOME\Desktop\MavenDemo
   ```
2. **Verify `pom.xml` has JUnit test dependency:**
   ```xml
   <dependency>
       <groupId>junit</groupId>
       <artifactId>junit</artifactId>
       <version>4.13.2</version>
       <scope>test</scope>
   </dependency>
   ```
3. **Check `src\test\java\com\demo\AppTest.java` exists:**
   ```java
   package com.demo;
   import org.junit.Test;
   import static org.junit.Assert.*;

   public class AppTest {
       @Test
       public void testApp() {
           String text = "DevOps";
           assertEquals(6, text.length());
       }
   }
   ```
4. **Run the 3 Maven build phases inside `MavenDemo`:**
   - **Compile source code** (outputs `.class` files to `target\classes`):
     ```powershell
     mvn compile
     ```
   - **Run JUnit unit tests** (outputs `Tests run: 1, Failures: 0`):
     ```powershell
     mvn test
     ```
   - **Generate JAR artifact** (creates `target\MavenDemo-1.0-SNAPSHOT.jar`):
     ```powershell
     mvn package
     ```
5. **Confirm the JAR file was created:**
   ```powershell
   dir target
   ```

> **Show Examiner:** `BUILD SUCCESS` for `mvn compile`, `mvn test`, `mvn package`, and the `.jar` file inside `target\`.

---

## Q.2) Use Git commands: `status`, `log`, `diff` (working dir vs last commit), `commit`, chronological history `[13 M]`

1. **Create project, initialize Git, and make first commit:**
   ```powershell
   mkdir GitCmds
   cd GitCmds
   git init
   echo "Line 1: Initial text" > notes.txt
   git status
   git add notes.txt
   git commit -m "Initial commit: added notes.txt"
   ```
2. **Modify the file without staging, then check `status` and `diff`:**
   ```powershell
   echo "Line 2: Uncommitted change" >> notes.txt
   git status
   git diff
   ```
   *(Notice `git diff` shows `+Line 2: Uncommitted change` in green comparing working directory vs last commit!)*
3. **View log history:**
   ```powershell
   git log
   ```
4. **Stage and commit the modification:**
   ```powershell
   git add notes.txt
   git commit -m "Updated notes.txt with Line 2"
   ```
5. **Display chronological history of commits (oldest to newest):**
   ```powershell
   git log --reverse --oneline
   ```
