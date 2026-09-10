# Python Site Uptime Monitor

A lightweight, automated website uptime monitoring tool built with **Python**, containerized using **Docker**, and orchestrated with **Docker Compose**. It periodically checks the status of configured websites and logs their availability.

---

## 🚀 Features

- **Automated Monitoring:** Checks multiple URLs at a customizable time interval.
- **Multi-Container Architecture:** Ready-to-go setup with an isolated Python application and a Redis backend.
- **Environment Driven:** Fully configurable via Docker environment variables.
- **Production Ready:** Optimized Docker image with auto-restart policies.

---

## 🛠️ Tech Stack

- **Language:** Python 3.11
- **HTTP requests:** `requests`
- **Backend (declared, not yet wired up):** Redis 7 (Alpine) — see note under [Monitoring Results](#-monitoring-results)
- **Containerization:** Docker & Docker Compose

---

## 📦 Getting Started

### Prerequisites

Make sure you have Docker and Docker Compose installed on your system.

### Installation & Running

1. **Clone the repository:**

```bash
git clone https://github.com/sina-mansouri/python-site-uptime-monitor.git
cd python-site-uptime-monitor
```

2. **Build and start the containers:**

```bash
docker compose up -d --build
```

This builds the Python monitoring image and starts both the `monitor` and `redis` services in the background.

3. **Verify it's running:**

```bash
docker compose ps
docker compose logs -f monitor
```

---

## ⚙️ Configuration

The app is configured entirely through environment variables, set in `docker-compose.yml`:

| Variable   | Description                              | Default (if unset)                          | Set in `docker-compose.yml` |
|------------|-------------------------------------------|-----------------------------------------------|-------------------------------|
| `SITES`    | Comma-separated list of URLs to monitor   | `https://google.com,https://github.com`       | `https://github.com, https://google.com, https://python.org` |
| `INTERVAL` | Time between checks, in seconds           | `60`                                           | `30` |

Edit the `environment:` section under the `monitor` service in `docker-compose.yml` to monitor your own sites or change the check interval.

---

## 📊 Monitoring Results

The `monitor` container checks every site in `SITES` on each interval and prints the result to its console output:

- `[ONLINE] <url> is up and running. Status: 200`
- `[WARNING] <url> returned status code: <code>` — site responded, but not with `200`
- `[OFFLINE] ALERT! <url> is down. Error: <exception>` — request failed or timed out (10s timeout)

Follow the logs live with:

```bash
docker compose logs -f monitor
```

> ⚠️ **Note:** The `redis` service is defined in `docker-compose.yml` but is **not currently used** by `app/main.py` — results are only printed to stdout and nothing is persisted. Either wire up Redis to store status history, or remove the `redis` service until it's needed.

---

## 🛑 Stopping

```bash
docker compose down
```

Add the `-v` flag (`docker compose down -v`) if you also want to remove the Redis data volume.

---

## 📂 Project Structure

```
python-site-uptime-monitor/
├── app/
│   ├── main.py            # Monitoring application entry point
│   └── requirements.txt   # Python dependencies
├── Dockerfile
├── docker-compose.yml
├── .gitignore
├── LICENSE
└── README.md
```

---

## 📄 License

---
## 👤 Author

**Sina Mansouri**
GitHub: [@sina-mansouri](https://github.com/sina-mansouri)

This project is licensed under the **MIT License**. See the [LICENSE](./LICENSE) file for details.


