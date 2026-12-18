# Master Maven Guide (Covers Slips 01, 04, 09, 16, 22)

One single copy-paste process covers **all 5 Maven slips** (no Eclipse or extra IDE needed — just **PowerShell**, and optionally `code .` to view in VS Code):
- **Slips 01, 16, 22:** Create Java project using Maven, add dependencies, configure `pom.xml`, and `mvn compile`.
- **Slip 04:** Configure Maven to compile code, run tests, and generate JAR artifact.
- **Slip 09:** Explain how to set up and manage dependencies in Maven (`pom.xml`, compile, test, JAR).

---

## Step 1: Open PowerShell & Check Maven
```powershell
mvn -version
```

## Step 2: Create Project Folder & All 3 Files on Desktop (One Paste!)
Paste this in PowerShell — it creates `Desktop\MavenDemo` with the exact Maven folder structure (`pom.xml`, `App.java`, `AppTest.java`) automatically:

```powershell
cd $HOME\Desktop
mkdir MavenDemo\src\main\java\com\demo
mkdir MavenDemo\src\test\java\com\demo
cd MavenDemo

@"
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
"@ | Set-Content -Encoding Ascii pom.xml

@"
package com.demo;

import org.apache.commons.lang3.StringUtils;

public class App {
    public static void main(String[] args) {
        String text = "DevOps Maven Demo";
        System.out.println("Original : " + text);
        System.out.println("Reversed : " + StringUtils.reverse(text));
    }
}
"@ | Set-Content -Encoding Ascii src\main\java\com\demo\App.java

@"
package com.demo;

import org.junit.Test;
import static org.junit.Assert.*;

public class AppTest {
    @Test
    public void testApp() {
        String text = "DevOps";
        assertEquals(6, text.length());
        assertTrue(text.contains("Dev"));
    }
}
"@ | Set-Content -Encoding Ascii src\test\java\com\demo\AppTest.java
```

*(Optional: type `code .` to open `Desktop\MavenDemo` in VS Code to inspect/show the folder tree!)*

> **Note if `maven.compiler.source` error happens on older JDK (e.g., Java 8):** Open `pom.xml` and change `17` to `1.8` in both `<maven.compiler.source>` and `<maven.compiler.target>`.

## Step 3: Run the Maven Build Commands (Inside `Desktop\MavenDemo`)
1. **Compile code** (creates `.class` files in `target\classes`):
   ```powershell
   mvn compile
   ```
2. **Run JUnit tests** (shows `Tests run: 1, Failures: 0`):
   ```powershell
   mvn test
   ```
3. **Generate JAR artifact** (creates `target\MavenDemo-1.0-SNAPSHOT.jar`):
   ```powershell
   mvn package
   dir target
   ```
4. *(Optional)* Run your main class:
   ```powershell
   mvn exec:java -Dexec.mainClass="com.demo.App"
   ```

> **Show Examiner:** `pom.xml`, `BUILD SUCCESS` for `mvn compile` / `mvn test` / `mvn package`, and the `.jar` inside `target\`.
