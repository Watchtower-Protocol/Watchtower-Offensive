# Watchtower-Offensive

**Watchtower-Offensive** is the centralized Red Team orchestration module for the Watchtower ecosystem. Designed to integrate directly with Watchtower's autonomous AI agents, it provisions dynamic network penetration testing tools and deep-scan AST source-code hunters.

Built with a graceful-degradation architecture, it can leverage ephemeral Docker Kali containers for heavy exploits, or seamlessly fall back to pure-Python testing libraries for lightweight, zero-dependency environments.

## Features
- **Network Pentesting Agent**: Leverages `nmap`, `masscan`, and `sqlmap` to perform surface mapping and vulnerability probing across domains.
- **Source-Code Hunter**: Performs recursive static AST logic scanning to identify Zero-Days, hardcoded credentials, and unsafe function execution paths.
- **Purple Team Ready**: Interfaces directly with the main Watchtower suite's `watchtower_purple_drill.py` to generate automated `Cyber Resilience Reports`.

## Usage
This module is intended to be invoked autonomously by your instance of Watchtower.

However, you can test it directly via CLI:
```bash
python3 -m watchtower_offensive.cli network_pentest 127.0.0.1
python3 -m watchtower_offensive.cli source_hunt /path/to/target_code
```

## Setup & Fallbacks
If Docker is installed and running, Watchtower-Offensive will sandbox all heavy requests into a Kali Linux container.
If Docker is absent, the suite falls back to native Python sockets (`scapy`, `impacket`) to maintain Watchtower's zero-dependency footprint.
