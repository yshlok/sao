# Master Maven Guide (Covers Slips 01, 04, 09, 16, 22)

One single Maven project covers **all 5 Maven slips**:
- **Slips 01, 16, 22:** Create Java project using Maven, add dependencies, configure `pom.xml`, and `mvn compile`.
- **Slip 04:** Configure Maven to compile code, run tests, and generate JAR artifact.
- **Slip 09:** Explain how to set up and manage dependencies in Maven (`pom.xml`, compile, test, JAR).

---

## Step 1: Verify Maven & Create Project
```powershell
mvn -version
```
Copy **`Sample_Projects\MavenDemo`** to your working folder (or generate via command if internet works):
```powershell
mvn archetype:generate -DgroupId=com.demo -DartifactId=MavenDemo -DarchetypeArtifactId=maven-archetype-quickstart -DinteractiveMode=false
cd MavenDemo
```

## Step 2: Configure `pom.xml` & Dependencies
Open `pom.xml` and make sure `<dependencies>` includes `commons-lang3` and `junit`:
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

## Step 3: Source & Test Files
- **`src\main\java\com\demo\App.java`:** uses `StringUtils.reverse(text)` from `commons-lang3`.
- **`src\test\java\com\demo\AppTest.java`:** JUnit `@Test` checking `assertEquals(...)`.

## Step 4: Run the 3 Maven Build Commands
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

> **Show Examiner:** `pom.xml`, `BUILD SUCCESS` for `mvn compile` / `mvn test` / `mvn package`, and the `.jar` inside `target\`.
