# WellKnownFileInspector

Inspect robots.txt, security.txt, and sitemap.xml of a website.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Inspect a site:

```bash
python web/WellKnownFileInspector/WellKnownFileInspector.py https://example.com
```

## Notes

- Reads `robots.txt`, `/.well-known/security.txt`, and `sitemap.xml` (first 512 KiB each).
- Only the scheme and host of the address are used.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
