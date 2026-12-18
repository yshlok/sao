# Master Docker Guide (Covers Slips 02, 10, 11, 12, 22)

One single process satisfies **all 5 Docker slips**:
- **Slip 02:** `nginx` base image + copy HTML to `/usr/share/nginx/html/` + map `8080:80` + stop & remove container.
- **Slips 10 & 22:** `"Hello, World!"` HTML + official web server image + build, tag, run on `localhost:8080`.
- **Slips 11 & 12:** Containerize and deploy a basic web app using Docker.

---

## Step 1: Start Docker Desktop (Windows 10)
1. Open **Docker Desktop** and wait until the bottom-left status is **Engine running** (green).
2. Open PowerShell / CMD and check:
   ```powershell
   docker --version
   ```

## Step 2: Create Folder, `index.html`, and `Dockerfile`
*(Ready files are also in `Sample_Projects/DockerHTML/`.)*

```powershell
mkdir DockerDemo
cd DockerDemo
```

Create **`index.html`**:
```html
<!DOCTYPE html>
<html>
<head><title>Docker Web App</title></head>
<body><h1>Hello, World!</h1></body>
</html>
```

Create **`Dockerfile`** *(exact spelling, NO `.txt` extension!)*:
```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
```
> **Notepad Trap:** Save as `"All Files"` named `Dockerfile`, otherwise Windows saves `Dockerfile.txt`. Verify with `dir` in PowerShell.

## Step 3: Build & Tag the Image
```powershell
docker build -t my-nginx-app:v1 .
docker images
```
*(Do not forget the `.` at the end!)*

## Step 4: Run Container & Verify in Browser
```powershell
docker run -d --name web-demo -p 8080:80 my-nginx-app:v1
docker ps
```
- Open Chrome/Edge -> **`http://localhost:8080`** -> shows **`Hello, World!`**
- **Show the examiner `docker ps` and `http://localhost:8080` BEFORE Step 5!**

## Step 5: Stop & Remove Container (Required for Slip 02)
```powershell
docker stop web-demo
docker rm web-demo
docker ps -a
```
*(Optional to delete image too: `docker rmi my-nginx-app:v1`)*

---

## Common Fixes
- **Port 8080 already in use** (e.g., Jenkins is running on 8080): use `-p 8081:80` and open `http://localhost:8081`.
- **Container name already exists:** run `docker rm -f web-demo` first.
