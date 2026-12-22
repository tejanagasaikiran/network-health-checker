# Network Health Checker

A Python network diagnostics portfolio project for checking DNS resolution and TCP port reachability, with clear pass/fail reporting for operations handovers.

## Why I built it
Network fault isolation starts with simple questions: does the name resolve, is the service reachable, and where does the path stop working? This tool packages those checks into a repeatable report.

> Portfolio demo. It does not scan networks or bypass security controls. Use only on systems you own or are authorised to test. Development was AI-assisted; I reviewed and tested it and can explain the networking concepts.

## Concepts I can explain
- DNS lookup and why name failure differs from connectivity failure
- TCP three-way handshake and port reachability
- Timeouts, latency and packet-loss symptoms
- BGP/OSPF at concept level: routing protocols exchange reachability information; this demo does not configure routers

## Run
```bash
python3 checker.py example.com 443
python3 -m unittest
```
