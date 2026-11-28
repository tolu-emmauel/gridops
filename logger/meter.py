#!/usr/bin/env python3
"""GridOps Lab 1: simulated single-phase power meter.

Writes one reading every 5 seconds to data/power_log.csv and prints it.
Power (W) = Voltage (V) x Current (A) x Power factor.
"""
import csv
import math
import os
import random
import time
from datetime import datetime

INTERVAL_S = 5
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
LOG_FILE = os.path.join(DATA_DIR, "power_log.csv")


def load_current(now: datetime) -> float:
    """Current in amps that follows a simple daily load profile.

    Low overnight, a morning peak around 08:00 and an evening peak around 19:00.
    """
    hour = now.hour + now.minute / 60
    base = 2.0
    morning = 6.0 * math.exp(-((hour - 8) ** 2) / 2)
    evening = 9.0 * math.exp(-((hour - 19) ** 2) / 3)
    return base + morning + evening + random.uniform(-0.3, 0.3)


def read_meter(now: datetime) -> dict:
    voltage = random.gauss(230.0, 1.5)          # UK nominal 230 V
    current = max(0.0, load_current(now))
    pf = random.uniform(0.90, 0.98)
    power = voltage * current * pf              # real power in watts
    return {
        "timestamp": now.isoformat(timespec="seconds"),
        "voltage_v": round(voltage, 1),
        "current_a": round(current, 2),
        "power_factor": round(pf, 3),
        "power_w": round(power, 1),
    }


def main() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    new_file = not os.path.exists(LOG_FILE)
    energy_kwh = 0.0
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "voltage_v", "current_a",
                             "power_factor", "power_w", "energy_kwh"])
        while True:
            r = read_meter(datetime.now())
            energy_kwh += r["power_w"] * INTERVAL_S / 3600 / 1000
            row = [r["timestamp"], r["voltage_v"], r["current_a"],
                   r["power_factor"], r["power_w"], round(energy_kwh, 5)]
            writer.writerow(row)
            f.flush()
            print(",".join(str(x) for x in row), flush=True)
            time.sleep(INTERVAL_S)


if __name__ == "__main__":
    main()