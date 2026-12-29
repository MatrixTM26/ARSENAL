# SubnetCalculator

Calculate IPv4 and IPv6 subnet boundaries, splits, and membership.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Summarize a network:

```bash
python network/SubnetCalculator/SubnetCalculator.py 192.168.1.10/24
```

Split into smaller networks:

```bash
python network/SubnetCalculator/SubnetCalculator.py 10.0.0.0/24 --Split 26
```

Check membership:

```bash
python network/SubnetCalculator/SubnetCalculator.py 10.0.0.0/8 --Contains 10.20.30.40
```

IPv6:

```bash
python network/SubnetCalculator/SubnetCalculator.py 2001:db8::/48
```

## Notes

- `--Split` lists at most 256 subnets and always reports the total count.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
