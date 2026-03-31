# Multithreaded Port Scanner

A fast multithreaded TCP port scanner written in Python.  
It scans a target host for open ports and identifies common services running on them.

## Features

- Multithreaded scanning for faster performance
- Custom port range scanning
- Service detection for common ports
- Basic banner grabbing
- Colored terminal output

## Requirements

- Python 3.x
- colorama

Install dependency:

```bash
pip install colorama
```

## Usage

Basic scan:

```bash
python portscanner.py --target example.com
```

Scan specific port range:

```bash
python portscanner.py --target example.com --ports 1-1000
```

Custom thread count:

```bash
python portscanner.py --target example.com --ports 1-65535 --threads 200
```

## Example Output

```
PORT    STATE     SERVICE     BANNER
22      OPEN      SSH         OpenSSH
80      OPEN      HTTP        Server: nginx
443     OPEN      HTTPS       Server: cloudflare
```

## Project Structure

```
portscanner.py   # Main scanner script
services.py      # Common port-service mappings
```

## Disclaimer

This tool is intended for **educational purposes and authorized security testing only**.  
Do not scan networks or systems without permission.

## Author

Cybersecurity student interested in networking and security tools.