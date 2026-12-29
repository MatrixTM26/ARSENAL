# HexDumper

Dump binary data as hexadecimal and restore it back.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Dump a file:

```bash
python binary/HexDumper/HexDumper.py Dump --File sample.bin
```

Dump a slice:

```bash
python binary/HexDumper/HexDumper.py Dump --File sample.bin --Offset 64 --Length 128
```

Plain hexadecimal:

```bash
python binary/HexDumper/HexDumper.py Dump --Text "Arsenal" --Plain
```

Restore bytes from hexadecimal:

```bash
python binary/HexDumper/HexDumper.py Restore --Text "41 72 73 65 6e 61 6c" --Output restored.bin
```

## Notes

- `Restore` accepts plain hexadecimal. Use `Dump --Plain` for round trips.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
