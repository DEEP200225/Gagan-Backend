import requests
import time
import threading
from datetime import datetime

BACKEND_URL = "http://127.0.0.1:8001/heartbeat"
INTERVAL_SECONDS = 30


def send_heartbeat_loop(station_id):
    print(f"Station {station_id} heartbeat thread started.")

    while True:
        try:
            response = requests.post(
                BACKEND_URL,
                json={"station_id": station_id}
            )

            if response.status_code == 200:
                data = response.json()
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] "
                    f"Station {station_id} OK | last_seen={data['last_seen']}"
                )
            else:
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] "
                    f"Station {station_id} ERROR {response.status_code}"
                )

        except Exception as e:
            print(
                f"[{datetime.now().strftime('%H:%M:%S')}] "
                f"Station {station_id} CONNECTION ERROR: {e}"
            )

        time.sleep(INTERVAL_SECONDS)


def main():
    print("=== GAGAN Multi-Station Heartbeat Sender ===")

    # Add as many stations as you want here
    station_ids = [1, 2]

    threads = []

    for station_id in station_ids:
        thread = threading.Thread(
            target=send_heartbeat_loop,
            args=(station_id,),
            daemon=True
        )
        thread.start()
        threads.append(thread)

    print("All station heartbeat threads running...\nPress CTRL + C to stop.\n")

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()