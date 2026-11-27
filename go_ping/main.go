package main

import (
	"fmt"
	"net"
	"time"
)

type Result struct {
	Target  string
	Online  bool
	Latency time.Duration
}

func checkTarget(target string, ch chan<- Result) {
	start := time.Now()
	conn, err := net.DialTimeout("tcp", target, 2*time.Second)
	elapsed := time.Since(start)

	if err != nil {
		ch <- Result{Target: target, Online: false, Latency: elapsed}
		return
	}
	conn.Close()
	ch <- Result{Target: target, Online: true, Latency: elapsed}
}

func main() {
	targets := []string{
		"127.0.0.1:8080", // Local klog_web dashboard (if running)
		"127.0.0.1:9090", // Local Rust TCP echo server (if running)
		"github.com:443",
		"debian.org:443",
		"fedoraproject.org:443",
	}

	ch := make(chan Result, len(targets))

	// Launch a concurrent goroutine for every target simultaneously
	for _, t := range targets {
		go checkTarget(t, ch)
	}

	fmt.Printf("%-24s %-10s %s\n", "TARGET", "STATUS", "LATENCY")
	fmt.Println("------------------------------------------------")

	for range targets {
		res := <-ch
		if res.Online {
			fmt.Printf("%-24s \033[32m%-10s\033[0m %v\n", res.Target, "UP", res.Latency.Round(time.Millisecond))
		} else {
			fmt.Printf("%-24s \033[31m%-10s\033[0m -\n", res.Target, "DOWN")
		}
	}
}

