# PortScanner

Multithreaded TCP connect port scanner with optional banner grabbing.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Scan common ports:

```bash
python network/PortScanner/PortScanner.py 127.0.0.1
```

Scan a range and read banners:

```bash
python network/PortScanner/PortScanner.py 127.0.0.1 --Ports 20-25,80,443 --Banner
```

Gentle scan with JSON output:

```bash
python network/PortScanner/PortScanner.py 127.0.0.1 --Ports 1-1024 --Workers 50 --Timeout 2 --Structured
```

## Notes

- TCP connect scan, no root privileges required.
- Scan only systems you own or are authorized to test.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
