# QuickResponseGenerator

Generate QR codes in the terminal or as PNG and SVG images.

## Requirements

Python 3.8+ and `qrcode`.

## Usage

Run from the repository root.

Show in the terminal:

```bash
python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com"
```

Light terminal background:

```bash
python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Invert
```

Save a PNG image:

```bash
python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Output code.png --Scale 12
```

Save an SVG image:

```bash
python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Output code.svg --Correction High
```

## Notes

- PNG output is written by the tool itself, so Pillow is not required.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
