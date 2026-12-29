# FileIdentifier

Identify file types by magic bytes and report hashes and entropy.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Identify files:

```bash
python binary/FileIdentifier/FileIdentifier.py sample.bin README.md
```

JSON output:

```bash
python binary/FileIdentifier/FileIdentifier.py sample.bin --Structured
```

## Notes

- Entropy above 7.2 bits per byte usually means compressed or encrypted content.
- MD5 and SHA1 are included for indicator lookups, not for security.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
