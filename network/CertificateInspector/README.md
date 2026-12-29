# CertificateInspector

Inspect the TLS certificate, protocol, and cipher of a server.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Inspect a server:

```bash
python network/CertificateInspector/CertificateInspector.py example.com
```

Custom port and private certificate authority:

```bash
python network/CertificateInspector/CertificateInspector.py internal.lab --Port 8443 --AuthorityFile ca.pem
```

## Notes

- Exit code is 1 when the certificate is not trusted; the reason and fingerprint are still shown.
- Subject details are reported for trusted certificates only.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
