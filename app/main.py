import time
import requests
import os


SITES_TO_CHECK = os.getenv("SITES", "https://google.com,https://github.com").split(",")
CHECK_INTERVAL = int(os.getenv("INTERVAL", "60")) # Seconds

def check_uptime():
    print("Starting Website Uptime Monitor...")
    while True:
        for url in SITES_TO_CHECK:
            url = url.strip()
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    print(f"[ONLINE] {url} is up and running. Status: {response.status_code}")
                else:
                    print(f"[WARNING] {url} returned status code: {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"[OFFLINE] ALERT! {url} is down. Error: {e}")
                
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    check_uptime()