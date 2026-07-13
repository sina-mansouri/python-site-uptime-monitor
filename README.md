# Python Site Uptime Monitor

A lightweight, automated website uptime monitoring tool built with **Python**, containerized using **Docker**, and orchestrated with **Docker Compose**. It periodically checks the status of configured websites and logs their availability.

---

## 🚀 Features
* **Automated Monitoring:** Checks multiple URLs at a customizable time interval.
* **Multi-Container Architecture:** Ready-to-go setup with an isolated Python application and a Redis backend.
* **Environment Driven:** Fully configurable via Docker environment variables.
* **Production Ready:** Optimized Docker image with auto-restart policies.

---

## 🛠️ Tech Stack
* **Language:** Python 3.11
* **Database/Backend:** Redis 7 (Alpine)
* **Containerization:** Docker & Docker Compose

---

## 📦 Getting Started

### Prerequisites
Make sure you have Docker and Docker Compose installed on your system.

### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/sina-mansouri/python-site-uptime-monitor.git](https://github.com/sina-mansouri/python-site-uptime-monitor.git)
   cd python-site-uptime-monitor