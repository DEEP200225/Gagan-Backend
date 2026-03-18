import time
import requests
from datetime import datetime

# ---------------- CONFIG ----------------
SERVER_URL = "http://127.0.0.1:8001"   # change later to your server IP
HEARTBEAT_INTERVAL_SECONDS = 30        # send heartbeat every 30 sec


def send_heartbeat(station_id: int):
    url = f"{SERVER_URL}/heartbeat"
    payload = {"station_id": station_id}

    try:
        res = requests.post(url, json=payload, timeout=5)

        if res.status_code == 200:
            data = res.json()
            print(
                f"[{datetime.now().strftime('%H:%M:%S')}] "
                f"Heartbeat OK | Station {station_id} | last_seen={data.get('last_seen')}"
            )
        else:
            print(
                f"[{datetime.now().strftime('%H:%M:%S')}] "
                f"Heartbeat FAILED | Station {station_id} | Status={res.status_code} | {res.text}"
            )

    except Exception as e:
        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] "
            f"Heartbeat ERROR | Station {station_id} | {e}"
        )


def main():
    print("=== GAGAN Station Heartbeat Sender ===")
    station_id = int(input("Enter Station ID (example 1=Delhi, 2=Mumbai): "))

    print(f"Sending heartbeat for Station {station_id} every {HEARTBEAT_INTERVAL_SECONDS} seconds...")
    print("Press CTRL + C to stop.\n")

    while True:
        send_heartbeat(station_id)
        time.sleep(HEARTBEAT_INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
