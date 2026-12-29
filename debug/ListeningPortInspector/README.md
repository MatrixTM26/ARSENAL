# ListeningPortInspector

Show which ports are listening on this device and which process owns them.

## Requirements

Python 3.8+ and one of `ss`, `lsof`, or Windows `netstat`.

## Usage

Run from the repository root.

Show all listening ports:

```bash
python debug/ListeningPortInspector/ListeningPortInspector.py
```

Find who owns a port:

```bash
python debug/ListeningPortInspector/ListeningPortInspector.py --Port 8080
```

## Notes

- Process names may require elevated privileges.
- Recent Android versions restrict socket information without root.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
