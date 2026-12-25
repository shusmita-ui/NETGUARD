import csv
import os
from datetime import datetime

LOG_FILE = "failure_logs.csv"


def log_network_event(
    event_type,
    device_a,
    device_b,
    reachable_count,
    impacted_devices
):

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        # Create CSV header if file is new
        if not file_exists or os.path.getsize(LOG_FILE) == 0:

            writer.writerow([
                "Timestamp",
                "Event Type",
                "Device A",
                "Device B",
                "Reachable Devices",
                "Impacted Count",
                "Impacted Devices"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            event_type,
            device_a,
            device_b,
            reachable_count,
            len(impacted_devices),
            ", ".join(sorted(impacted_devices))
        ])

    print(f"\n{event_type} event saved to {LOG_FILE}")