# DeviceInformation

Show operating system, processor, memory, storage, network, and battery statistics.

## Requirements

Python 3.8+ (standard library only). Termux battery data needs the Termux:API app and `pkg install termux-api`.

## Usage

Run from the repository root.

Show statistics:

```bash
python system/DeviceInformation/DeviceInformation.py
```

JSON output:

```bash
python system/DeviceInformation/DeviceInformation.py --Structured
```

## Notes

- Works on Linux, macOS, Windows, and Termux.
- Values the platform does not expose are shown as `NotAvailable`.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
