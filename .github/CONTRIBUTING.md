# Contributing to ARSENAL

Thank you for helping improve ARSENAL. Contributions must respect the project's
responsible-use, security, and quality requirements.

## Ways to Contribute

- Report reproducible bugs.
- Propose or add a focused command-line tool.
- Improve documentation or examples.
- Fix defects or improve cross-platform behavior.
- Add or refine smoke tests.

Use the public issue tracker for bugs and feature requests. Report suspected
security vulnerabilities privately by following [SECURITY.md](SECURITY.md).

## Development Setup

ARSENAL requires Python 3.8 or newer.

### Linux and macOS

```bash
git clone https://github.com/MatrixTM26/ARSENAL.git
cd ARSENAL
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows

```powershell
git clone https://github.com/MatrixTM26/ARSENAL.git
cd ARSENAL
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Adding a Tool

1. Choose a category: `web`, `network`, `binary`, `debug`, `crypto`, `system`,
   or `developer`.
2. Create `<category>/<ToolName>/<ToolName>.py`.
3. Export a module-level `Description` string.
4. Implement a `Main` function.
5. Reuse `Application`, `Console`, `InputSource`, and `OutputTarget` from
   `core/Toolkit.py`.
6. Add `<category>/<ToolName>/README.md` with purpose, usage, arguments, and examples.
7. Add the tool to the relevant category README if the category list is maintained.

The launcher discovers tools automatically. Use `python Arsenal.py List` to verify that
the new tool appears.

## Project Conventions

- Use PascalCase for classes, functions, variables, commands, options, and output keys.
- Use full words instead of abbreviations in names.
- Keep Python or third-party library-required names unchanged.
- Do not add code comments unless the code is genuinely non-obvious.
- Keep output consistent with the existing CLI helpers.
- Avoid network or system calls outside clearly defined tool behavior.
- Use local test servers and loopback addresses in tests.
- Never place credentials, private keys, or real personal data in fixtures or examples.

## Testing

Run the smoke test before submitting:

```bash
python tests/SmokeTest.py
```

Add or update a smoke-test case for any tool behavior that affects command-line output,
return codes, file generation, or network operations. External optional dependencies
may be skipped by the existing smoke-test mechanism, but core behavior should be covered
where possible.

Test on supported platforms when a change is platform-specific. For network and security
tools, use systems and targets you own or have written permission to test.

## Pull Requests

Before opening a pull request:

- Create a focused branch.
- Keep the change small enough to review.
- Update or add documentation for user-visible changes.
- Run the smoke test and list the result in the pull request.
- Verify that no temporary, encrypted, or generated files remain in the change.
- Confirm that the change does not introduce a credential or secret.

PRs should describe:

- What changed and why.
- Which issue it closes, when applicable.
- How it was tested.
- Any platform, dependency, or compatibility considerations.

Maintainers may request changes or ask for additional tests. Be respectful and
preserve the existing project style.

## Responsible Use

ARSENAL contains security and network reconnaissance tools. Do not use or submit
changes intended to harm systems, evade authorization, or violate applicable law.
