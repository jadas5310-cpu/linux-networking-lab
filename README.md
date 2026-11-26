# Linux Networking Lab

Socket experiments, network auditing tools, and kernel network diagnostics built on Debian 13 (Trixie).

## Projects

* **`net_stats.py` (Python):** Parses `/proc/net/dev` directly from the Linux kernel to report total megabytes received (RX) and transmitted (TX) per network interface.
* **`net_audit.py` (Python):** Audits active listening TCP/UDP ports (`ss -tulpn`), established connections, and `ufw`/`nftables` firewall status.
* **`tcp_echo/` (Rust):** Multithreaded raw TCP echo server (`127.0.0.1:9090`) using `std::net::TcpListener` and worker threads to handle concurrent socket connections.

## Usage

* **Interface traffic stats:** `./net_stats.py`
* **Active socket & firewall audit:** `sudo ./net_audit.py`
* **TCP echo server:** Enter `tcp_echo/`, run `cargo run`, and test with `echo "hello" | nc -N 127.0.0.1 9090`.





