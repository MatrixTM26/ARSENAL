# ExecutableHeaderParser

Parse ELF, PE, and Mach-O headers and report binary hardening features.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Parse a Linux or Android binary:

```bash
python binary/ExecutableHeaderParser/ExecutableHeaderParser.py /bin/ls
```

Parse a Windows binary with JSON output:

```bash
python binary/ExecutableHeaderParser/ExecutableHeaderParser.py program.exe --Structured
```

## Notes

- ELF: PIE, non executable stack, RELRO, stack canary (heuristic).
- PE: ASLR, high entropy addresses, DEP, Control Flow Guard, writable and executable sections.
- Mach-O: PIE and stack execution flags, plus universal binary architectures.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
