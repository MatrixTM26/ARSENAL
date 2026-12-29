# DirectoryAnalyzer

Find the largest files and the space used by each file extension.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Analyze the current folder:

```bash
python system/DirectoryAnalyzer/DirectoryAnalyzer.py .
```

Top 25 entries:

```bash
python system/DirectoryAnalyzer/DirectoryAnalyzer.py . --Top 25 --Structured
```

## Notes

- Symbolic links are skipped and unreadable items are counted.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
