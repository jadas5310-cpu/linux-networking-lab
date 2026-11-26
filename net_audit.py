#!/usr/bin/env python3
import subprocess

def run_cmd(cmd: list[str]) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    return res.stdout.strip() or res.stderr.strip()

def main():
    print("==========================================")
    print("   DEBIAN 13 NETWORK & SOCKET AUDIT")
    print("==========================================\n")

    # 1. List all listening TCP and UDP ports (-tulpn)
    print("[1] Listening Ports (TCP/UDP):")
    listening = run_cmd(["ss", "-tulpn"])
    print(listening if listening else "  None found.")

    # 2. List currently established outbound/inbound TCP connections
    print("\n[2] Active Established TCP Connections:")
    established = run_cmd(["ss", "-tn", "state", "established"])
    print(established if established else "  No active connections.")

    # 3. Check firewall status (ufw or nftables)
    print("\n[3] Firewall Status:")
    ufw_out = run_cmd(["ufw", "status"])
    if "not found" not in ufw_out.lower() and "permission" not in ufw_out.lower():
        print(f"  {ufw_out}")
    else:
        nft_out = run_cmd(["nft", "list", "tables"])
        print(f"  nftables active tables: {nft_out or 'None (run with sudo to inspect rules)'}")

if __name__ == "__main__":
    main()

