# SecurityHeaderAnalyzer

Audit the HTTP security headers and cookie flags of a website.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Audit a site:

```bash
python web/SecurityHeaderAnalyzer/SecurityHeaderAnalyzer.py https://example.com
```

JSON output with a custom timeout:

```bash
python web/SecurityHeaderAnalyzer/SecurityHeaderAnalyzer.py https://example.com --Timeout 20 --Structured
```

## Notes

- Checks HSTS, CSP, content type options, frame protection, referrer policy, permissions policy, and cookie flags.
- Redirects are followed and the final response is evaluated.
- The score counts header presence. It does not prove that a policy is strong.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
