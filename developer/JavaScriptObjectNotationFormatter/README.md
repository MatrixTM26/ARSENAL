# JavaScriptObjectNotationFormatter

Format, minify, and strictly validate JSON documents.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Pretty print:

```bash
python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Format --File data.json --SortKeys
```

Minify:

```bash
python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Minify --File data.json --Output data.minimum.json
```

Strict validation:

```bash
python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Validate --File data.json
```

## Notes

- Duplicate keys, `NaN`, and `Infinity` are rejected.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
