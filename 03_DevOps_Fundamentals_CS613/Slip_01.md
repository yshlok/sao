# Slip 01 — Git Local Basics & Maven Java Project

---

## Q.1) Create a simple project, initialize Git, stage file, and commit with a descriptive message `[13 M]`

### Step-by-Step Instructions (Windows 10 PowerShell / CMD)
1. **Create a project folder and a simple code file:**
   ```powershell
   mkdir GitDemo
   cd GitDemo
   echo "print('Hello DevOps')" > app.py
   ```
2. **Initialize Git in this folder:**
   ```powershell
   git init
   ```
3. **Check repository status (shows `app.py` as untracked in red):**
   ```powershell
   git status
   ```
4. **Add the file to the staging area (and check status again — now green):**
   ```powershell
   git add app.py
   git status
   ```
5. **Commit the staged file with a descriptive message:**
   ```powershell
   git commit -m "Initial commit: added simple Python app"
   ```
6. **Make one small edit, stage, commit again, and view history:**
   ```powershell
   echo "print('Updated')" >> app.py
   git add app.py
   git commit -m "Updated app.py with second print statement"
   git log --oneline
   ```

> **Show Examiner:** Terminal output of `git status`, `git commit`, and `git log --oneline`.

---

## Q.2) Create a simple Java project using Maven, add dependencies, configure `pom.xml`, and compile `[13 M]`

### Step-by-Step Instructions (Windows 10)
1. **Verify Maven and Java are installed:**
   ```powershell
   mvn -version
   ```
2. **Create a Maven project (Method A — command, OR Method B — copy `Sample_Projects\MavenDemo`):**
   ```powershell
   mvn archetype:generate -DgroupId=com.demo -DartifactId=MavenDemo -DarchetypeArtifactId=maven-archetype-quickstart -DinteractiveMode=false
   cd MavenDemo
   ```
   *(If the lab PC has no internet for `archetype:generate`, just create the folders manually: `MavenDemo\src\main\java\com\demo\App.java` and `MavenDemo\pom.xml`, or copy from `Sample_Projects\MavenDemo`.)*
3. **Open `pom.xml` in VS Code / Notepad and check `<dependencies>`:**
   ```xml
   <project xmlns="http://maven.apache.org/POM/4.0.0"
            xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
            xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/POM/4.0.0/xsd/maven-4.0.0.xsd">
       <modelVersion>4.0.0</modelVersion>
       <groupId>com.demo</groupId>
       <artifactId>MavenDemo</artifactId>
       <version>1.0-SNAPSHOT</version>
       <properties>
           <maven.compiler.source>17</maven.compiler.source>
           <maven.compiler.target>17</maven.compiler.target>
       </properties>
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
   </project>
   ```
4. **Edit `src\main\java\com\demo\App.java` to use the added dependency:**
   ```java
   package com.demo;
   import org.apache.commons.lang3.StringUtils;

   public class App {
       public static void main(String[] args) {
           String text = "DevOps Maven";
           System.out.println("Reversed: " + StringUtils.reverse(text));
       }
   }
   ```
5. **Compile the project using Maven:**
   ```powershell
   mvn compile
   ```
6. **Optional (run the compiled main class):**
   ```powershell
   mvn exec:java -Dexec.mainClass="com.demo.App"
   ```

> **Show Examiner:** `pom.xml` showing dependencies and `BUILD SUCCESS` output of `mvn compile`.
