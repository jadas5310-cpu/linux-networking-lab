#!/usr/bin/env python3
from pathlib import Path

def read_net_dev():
    lines = Path("/proc/net/dev").read_text(encoding="utf-8").splitlines()
    print(f"{'Interface':<12} {'RX (MB)':>12} {'TX (MB)':>12}")
    print("-" * 38)

    # Skip the first two header lines in /proc/net/dev
    for line in lines[2:]:
        if ":" not in line:
            continue
        iface, data = line.split(":", 1)
        fields = data.split()
        rx_mb = int(fields) / (1024 * 1024)
        tx_mb = int(fields) / (1024 * 1024)
        print(f"{iface.strip():<12} {rx_mb:>12.2f} {tx_mb:>12.2f}")

if __name__ == "__main__":
    read_net_dev()

