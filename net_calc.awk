#!/usr/bin/awk -f

BEGIN {
    printf "%-12s %12s %12s %12s\n", "INTERFACE", "RX (MB)", "TX (MB)", "TOTAL (MB)"
    print "----------------------------------------------------"
}

# Skip the first 2 header lines of /proc/net/dev
NR > 2 {
    # Strip trailing colon from interface name ($1)
    gsub(":", "", $1)
    rx_mb = $2 / (1024 * 1024)
    tx_mb = $10 / (1024 * 1024)
    total = rx_mb + tx_mb

    total_rx += rx_mb
    total_tx += tx_mb

    printf "%-12s %12.2f %12.2f %12.2f\n", $1, rx_mb, tx_mb, total
}

END {
    print "----------------------------------------------------"
    printf "%-12s %12.2f %12.2f %12.2f\n", "ALL TOTAL", total_rx, total_tx, total_rx + total_tx
}

