# Local Setup & Automation Documentation

## 1. Project Overview
This project is built with a Node.js/TypeScript frontend and utilizes the Twenty CRM framework. It requires:
- **Node.js**: v22+ (managed via NVM)
- **Package Manager**: Yarn Berry (v4.13.0) via Corepack
- **Containerization**: Docker (for backend database and services)

---

## 2. Automation Script (`automate_setup.py`)
Per requirements, automation is implemented strictly using Python (`subprocess` module) rather than shell scripts:
- Installs dependencies using Yarn 4.
- Starts the containerized Twenty services via Docker.
- Launches the local development server.

### How to Run:
```bash
python3 automate_setup.py

## 3. Issues Faced & Solutions

### Issue 1: Node.js & Yarn Version Incompatibility
- **Problem:** Default Ubuntu system packages provided Node v18 and Yarn v1.22, failing Yarn 4 / Corepack engine requirements.
- **Solution:** Installed Node Version Manager (`nvm`), upgraded to Node v22 LTS, enabled corepack, and executed `yarn install` natively.

### Issue 2: WSL2 Docker Connection & Daemon Setup
- **Problem:** WSL2 could not initially communicate with Docker Desktop, causing `/var/run/docker.sock` errors.
- **Solution:** Enabled WSL integration inside Docker Desktop settings under **Resources > WSL Integration** for the distribution.

### Issue 3: Initial Database Seed Timeout
- **Problem:** Slow file I/O on WSL caused the initial container seed to exceed the startup timeout on first run.
- **Solution:** Verified container background logs via `yarn twenty docker:logs` to confirm completion before re-running the launch command.
