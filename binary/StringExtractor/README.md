# StringExtractor

Extract readable strings and indicators from binary files.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

All ASCII and UTF-16 strings:

```bash
python binary/StringExtractor/StringExtractor.py --File sample.bin
```

Only web addresses, without repeats:

```bash
python binary/StringExtractor/StringExtractor.py --File sample.bin --Match UniformResourceLocator --Unique
```

Long strings with offsets:

```bash
python binary/StringExtractor/StringExtractor.py --File sample.bin --MinimumLength 10 --Offsets
```

## Notes

- Filters: `UniformResourceLocator`, `InternetProtocolAddress`, `Email`.
- Large files are memory mapped.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
