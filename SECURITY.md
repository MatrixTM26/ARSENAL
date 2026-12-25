# Security Policy

## Supported Versions

ARSENAL is maintained from the `main` branch. Please report security issues against
the latest commit from `main`.

| Version | Supported |
| --- | --- |
| Latest `main` | Yes |
| Older commits and releases | No |

## Reporting a Vulnerability

Please do not open a public GitHub issue for a suspected vulnerability.

Report vulnerabilities privately through GitHub Security Advisories:

1. Open https://github.com/MatrixTM26/ARSENAL/security/advisories/new.
2. Include a clear description, affected component, and reproduction steps.
3. Provide a minimal proof of concept where safe and authorized.
4. Add the environment details, Python version, operating system, and any relevant logs.

Please give the maintainers reasonable time to investigate and prepare a fix before
public disclosure. If a fix is released, credit will be given when the reporter agrees
to it.

## Scope

ARSENAL is intended for authorized security testing and defensive administration.
Use the tools only on systems you own or have explicit permission to test.

In scope for security reports:

- Command injection and unsafe process execution.
- Unsafe file handling, path traversal, or unintended data disclosure.
- Cryptographic implementation errors and insecure secret handling.
- Network operations that can unexpectedly execute without user intent.
- Dependency vulnerabilities that materially affect ARSENAL.

Denial-of-service testing, data destruction, credential harvesting, and exploitation
of third-party systems are outside the authorized reporting scope.

## Disclosure and Response

We aim to acknowledge valid reports promptly and will work with the reporter to:

- Confirm and reproduce the issue.
- Determine affected versions and components.
- Prepare and test a fix.
- Publish a security advisory and recommend an upgrade or workaround.
