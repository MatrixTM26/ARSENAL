# UniformResourceLocatorEncoder

Encode, decode, and dissect web addresses (URL).

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Percent encode:

```bash
python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Encode --Text "hello world & more"
```

Form encoding, spaces become +:

```bash
python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Encode --Text "hello world" --Plus
```

Decode:

```bash
python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Decode --Text "hello%20world"
```

Break an address into parts:

```bash
python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Parse --Text "https://example.com:8443/search?q=arsenal&page=2"
```

## Notes

- `--Safe "/:"` keeps the listed characters unencoded.
- Input can also come from `--File` or a pipe.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
