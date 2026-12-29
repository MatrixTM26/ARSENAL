# BaseEncoder

Encode and decode Base16, Base32, Base64, web-safe Base64, and Base85.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Encode:

```bash
python crypto/BaseEncoder/BaseEncoder.py Encode --Text "Arsenal"
```

Decode:

```bash
python crypto/BaseEncoder/BaseEncoder.py Decode --Text "QXJzZW5hbA=="
```

Web-safe Base64 of a file:

```bash
python crypto/BaseEncoder/BaseEncoder.py Encode --Scheme Base64WebSafe --File sample.bin --Output sample.txt
```

## Notes

- Schemes: Base16, Base32, Base64, Base64WebSafe, Base85.
- Encoding is not encryption.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
