# Slip 22 — Maven Java Project & Docker "Hello, World!" Web App

---

## Q.1) Create a simple Java project using Maven, add dependencies, configure `pom.xml`, and compile `[13 M]`

1. Check Maven: `mvn -version`
2. Create `Desktop\MavenDemo` using the copy-paste PowerShell commands in [`00_Maven.md`](00_Maven.md) (creates `pom.xml`, `App.java`, `AppTest.java` on Desktop).
3. Ensure `pom.xml` has dependencies (`commons-lang3` and `junit`) inside `<dependencies>`.
4. Compile and verify:
   ```powershell
   mvn compile
   mvn test
   mvn package
   ```

---

## Q.2) Install Docker, create HTML "Hello, World!", Dockerfile, build, tag, run on `localhost:8080` `[13 M]`

1. Start **Docker Desktop** on Windows 10 and verify: `docker --version`
2. Create `Desktop\DockerHello` with `index.html` and `Dockerfile` (paste in PowerShell):
   ```powershell
   cd $HOME\Desktop
   mkdir DockerHello
   cd DockerHello

   @"
   <h1>Hello, World!</h1>
   "@ | Set-Content -Encoding Ascii index.html

   @"
   FROM nginx:alpine
   COPY index.html /usr/share/nginx/html/index.html
   "@ | Set-Content -Encoding Ascii Dockerfile
   ```
3. Build, tag, and run container mapping port `8080` -> `80`:
   ```powershell
   docker build -t hello-world-web:v1 .
   docker run -d --name hello-web -p 8080:80 hello-world-web:v1
   ```
4. Open browser -> **`http://localhost:8080`** -> shows `Hello, World!`.
5. Show `docker ps`. When done, cleanup with `docker stop hello-web` and `docker rm hello-web`.
