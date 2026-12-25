# Support

Before asking for help, check the relevant documentation:

- [Project README](README.md)
- [Category and tool documentation](docs/README.md)
- Tool-level `README.md` files in the category directories.
- `python Arsenal.py List` for the available tools.
- `python Arsenal.py <ToolName> --help` for command-specific usage.

## Asking for Help

Use GitHub Issues for a reproducible bug or a documentation problem. Search existing
issues before creating a new one.

When reporting a problem, include:

- The complete command you ran.
- The expected and actual result.
- Your operating system and Python version.
- The ARSENAL commit or branch you used.
- Relevant error output, with secrets and personal data removed.
- Steps to reproduce the issue.

Use the appropriate issue template:

- **Bug Report** for unexpected or broken behavior.
- **Feature Request** for a new tool or enhancement.

Do not use issues to report vulnerabilities. Follow [SECURITY.md](SECURITY.md).

## Common Commands

```bash
python Arsenal.py List
python tests/SmokeTest.py
python Arsenal.py <ToolName> --help
```

Optional third-party packages are listed in [requirements.txt](requirements.txt).
