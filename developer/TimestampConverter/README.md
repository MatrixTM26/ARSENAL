# TimestampConverter

Convert between Unix timestamps and ISO 8601 date and time.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Current time:

```bash
python developer/TimestampConverter/TimestampConverter.py Now
```

Unix seconds or milliseconds to date:

```bash
python developer/TimestampConverter/TimestampConverter.py FromUnix 1798167600
```

Date to Unix:

```bash
python developer/TimestampConverter/TimestampConverter.py ToUnix 2026-12-25T10:00:00+07:00
```

## Notes

- Values of 100000000000 or more are read as milliseconds.
- A date without an offset is treated as local time.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
