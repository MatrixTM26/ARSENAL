# DomainNameResolver

Resolve host names, reverse addresses, and query DNS records.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Resolve a name with the system resolver:

```bash
python network/DomainNameResolver/DomainNameResolver.py Lookup example.com
```

Reverse lookup:

```bash
python network/DomainNameResolver/DomainNameResolver.py Reverse 1.1.1.1
```

Query mail records:

```bash
python network/DomainNameResolver/DomainNameResolver.py Records example.com --Type MX
```

## Notes

- `Records` uses Cloudflare DNS over HTTPS, so the queried name is sent to Cloudflare. Use `Lookup` for internal names.
- Supported types: A, AAAA, CNAME, MX, NS, TXT, SOA, CAA.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
