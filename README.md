# Linux Networking Lab

Socket experiments and kernel network diagnostics built on Debian 13 (Trixie).

## Projects

* **`net_stats.py` (Python):** Parses `/proc/net/dev` directly from the Linux kernel to report total megabytes received (RX) and transmitted (TX) per network interface.
* **`tcp_echo/` (Rust):** Multithreaded raw TCP echo server (`127.0.0.1:9090`) using `std::net::TcpListener` and worker threads to handle concurrent socket connections.

## Usage

* **Interface traffic stats:** `./net_stats.py`
* **TCP echo server:** Enter `tcp_echo/`, run `cargo run`, and test with `echo "hello" | nc -N 127.0.0.1 9090`.



