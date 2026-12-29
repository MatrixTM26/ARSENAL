# JavaScriptObjectNotationWebTokenInspector

Decode JSON Web Tokens, check time claims, and verify HMAC signatures.

## Requirements

Python 3.8+ (standard library only).

## Usage

Run from the repository root.

Decode a token:

```bash
python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt
```

Verify an HMAC signature (secret is read from an environment variable):

```bash
python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt --SecretVariable TokenSecret
```

JSON output:

```bash
python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt --Structured
```

## Notes

- Signature verification supports HS256, HS384, and HS512. RS and ES tokens are decoded but not verified.
- Exit code is 1 when the signature is invalid.
- Decoding is not verification: never trust claims from an unverified token.

Run with `--help` to see every option.

## Contact

[COSTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
