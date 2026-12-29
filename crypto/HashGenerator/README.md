# HashGenerator

Generate and verify file or text hashes, including keyed HMAC.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Hash text:

```bash
python crypto/HashGenerator/HashGenerator.py Generate --Text "Arsenal"
```

All algorithms for a file:

```bash
python crypto/HashGenerator/HashGenerator.py Generate --File sample.bin --Algorithm All
```

Verify a download:

```bash
python crypto/HashGenerator/HashGenerator.py Verify --File sample.bin --Expected PASTE_DIGEST_HERE
```

Keyed HMAC:

```bash
python crypto/HashGenerator/HashGenerator.py Generate --Text "payload" --KeyVariable SigningKey
```

## Notes

- `Verify` exits with code 1 on mismatch.
- MD5 and SHA1 are broken for security purposes.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
