# AndroidDebugBridgeRemote

Manage and debug your Android devices remotely through ADB.

## Requirements

Python 3.8+ and Android platform tools (`adb` in PATH). Termux: `pkg install android-tools`.

## Usage

Run from the repository root.

List devices:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Devices
```

Pair with wireless debugging (Android 11+):

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Pair 192.168.1.20:37123 123456
```

Connect:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Connect 192.168.1.20:5555
```

Switch a USB device to network debugging:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py EnableWireless --Port 5555
```

Device information:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Information
```

Screenshot:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Screenshot --Output screen.png
```

Recent errors:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Logcat --Lines 500 --Filter "*:E"
```

Install an application:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Install application.apk
```

Run a shell command:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Shell pm list packages -3
```

Select a device when several are connected:

```bash
python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py --Serial 192.168.1.20:5555 Information
```

## Notes

- The device must have USB or wireless debugging enabled and must approve this computer.
- `--Serial` goes before the command name.
- Run `Disconnect` when finished and do not leave network debugging enabled on untrusted networks.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
