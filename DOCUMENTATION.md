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