# SecretGenerator

Generate strong passwords, random tokens, and unique identifiers.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Password:

```bash
python crypto/SecretGenerator/SecretGenerator.py Password --Length 24
```

Several passwords without symbols:

```bash
python crypto/SecretGenerator/SecretGenerator.py Password --Count 5 --NoSymbols
```

API token:

```bash
python crypto/SecretGenerator/SecretGenerator.py Token --Bytes 48 --Format Base64WebSafe
```

Unique identifiers:

```bash
python crypto/SecretGenerator/SecretGenerator.py Identifier --Count 3
```

## Notes

- Uses the `secrets` module, which draws from the operating system random source.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
