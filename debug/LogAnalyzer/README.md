# LogAnalyzer

Summarize log levels, addresses, HTTP status codes, and failed logins.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Summarize a log:

```bash
python debug/LogAnalyzer/LogAnalyzer.py --File server.log
```

Only matching lines:

```bash
python debug/LogAnalyzer/LogAnalyzer.py --File server.log --Pattern "sshd" --Top 5
```

JSON output:

```bash
python debug/LogAnalyzer/LogAnalyzer.py --File server.log --Structured
```

## Notes

- Reads the log line by line, so large files are fine.
- Accepts piped input such as `journalctl`.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
