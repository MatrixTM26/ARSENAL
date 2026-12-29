# ARSENAL

A curated, cross platform collection of small tools for developers and cyber security practitioners.
Every tool is a focused command line program with its own documentation.

## Installation

Requires Python 3.8 or newer. Only `DataEncryptor` and `QuickResponseGenerator` need third party packages.

### Linux and macOS

```bash
cd ARSENAL
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
cd ARSENAL
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Termux

```bash
pkg update
pkg install python python-cryptography android-tools
pip install qrcode
cd ARSENAL
```

## Quick Start

```bash
python Arsenal.py List
python Arsenal.py DeviceInformation
python Arsenal.py BaseEncoder Encode --Text "hello"
python Arsenal.py QuickResponseGenerator --Text "https://github.com/MatrixTM26"
python Arsenal.py SubnetCalculator 192.168.1.0/24
```

On Linux, macOS, and Termux use `python3` if `python` is not available.

## Tools

### [Web Arsenal](web/README.md)

| Tool                                                                                                 | Description                                                           |
| ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| [UniformResourceLocatorEncoder](web/UniformResourceLocatorEncoder/README.md)                         | Encode, decode, and dissect web addresses (URL)                       |
| [JavaScriptObjectNotationWebTokenInspector](web/JavaScriptObjectNotationWebTokenInspector/README.md) | Decode JSON Web Tokens, check time claims, and verify HMAC signatures |
| [SecurityHeaderAnalyzer](web/SecurityHeaderAnalyzer/README.md)                                       | Audit the HTTP security headers and cookie flags of a website         |
| [WellKnownFileInspector](web/WellKnownFileInspector/README.md)                                       | Inspect robots.txt, security.txt, and sitemap.xml of a website        |

### [Network Arsenal](network/README.md)

| Tool                                                           | Description                                                          |
| -------------------------------------------------------------- | -------------------------------------------------------------------- |
| [PortScanner](network/PortScanner/README.md)                   | Multithreaded TCP connect port scanner with optional banner grabbing |
| [DomainNameResolver](network/DomainNameResolver/README.md)     | Resolve host names, reverse addresses, and query DNS records         |
| [SubnetCalculator](network/SubnetCalculator/README.md)         | Calculate IPv4 and IPv6 subnet boundaries, splits, and membership    |
| [CertificateInspector](network/CertificateInspector/README.md) | Inspect the TLS certificate, protocol, and cipher of a server        |

### [Binary Arsenal](binary/README.md)

| Tool                                                              | Description                                                            |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------- |
| [HexDumper](binary/HexDumper/README.md)                           | Dump binary data as hexadecimal and restore it back                    |
| [StringExtractor](binary/StringExtractor/README.md)               | Extract readable strings and indicators from binary files              |
| [FileIdentifier](binary/FileIdentifier/README.md)                 | Identify file types by magic bytes and report hashes and entropy       |
| [ExecutableHeaderParser](binary/ExecutableHeaderParser/README.md) | Parse ELF, PE, and Mach-O headers and report binary hardening features |

### [Debug Arsenal](debug/README.md)

| Tool                                                                 | Description                                                               |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| [AndroidDebugBridgeRemote](debug/AndroidDebugBridgeRemote/README.md) | Manage and debug your Android devices remotely through ADB                |
| [LogAnalyzer](debug/LogAnalyzer/README.md)                           | Summarize log levels, addresses, HTTP status codes, and failed logins     |
| [ListeningPortInspector](debug/ListeningPortInspector/README.md)     | Show which ports are listening on this device and which process owns them |

### [Cryptography and Encoding Arsenal](crypto/README.md)

| Tool                                                | Description                                                                  |
| --------------------------------------------------- | ---------------------------------------------------------------------------- |
| [BaseEncoder](crypto/BaseEncoder/README.md)         | Encode and decode Base16, Base32, Base64, web-safe Base64, and Base85        |
| [DataEncryptor](crypto/DataEncryptor/README.md)     | Encrypt and decrypt text or files with AES-256-GCM and a Scrypt password key |
| [HashGenerator](crypto/HashGenerator/README.md)     | Generate and verify file or text hashes, including keyed HMAC                |
| [SecretGenerator](crypto/SecretGenerator/README.md) | Generate strong passwords, random tokens, and unique identifiers             |

### [System Arsenal](system/README.md)

| Tool                                                    | Description                                                                        |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| [DeviceInformation](system/DeviceInformation/README.md) | Show operating system, processor, memory, storage, network, and battery statistics |
| [DirectoryAnalyzer](system/DirectoryAnalyzer/README.md) | Find the largest files and the space used by each file extension                   |

### [Developer Arsenal](developer/README.md)

| Tool                                                                                       | Description                                                |
| ------------------------------------------------------------------------------------------ | ---------------------------------------------------------- |
| [QuickResponseGenerator](developer/QuickResponseGenerator/README.md)                       | Generate QR codes in the terminal or as PNG and SVG images |
| [JavaScriptObjectNotationFormatter](developer/JavaScriptObjectNotationFormatter/README.md) | Format, minify, and strictly validate JSON documents       |
| [TimestampConverter](developer/TimestampConverter/README.md)                               | Convert between Unix timestamps and ISO 8601 date and time |

## Project Structure

```text
ARSENAL/
├── Arsenal.py
├── core/
├── docs/
├── tests/
├── web/
├── network/
├── binary/
├── debug/
├── crypto/
├── system/
└── developer/
```

## Adding a Tool

1. Create `<category>/<ToolName>/<ToolName>.py` with a `Description` string and a `Main` function.
2. Reuse `Application`, `Console`, `InputSource`, and `OutputTarget` from `core/Toolkit.py`.
3. Add a `README.md` next to it. The launcher discovers the tool automatically.

## Conventions

- No code comments.
- PascalCase for classes, functions, variables, commands, options, and output keys.
- Full words instead of abbreviations in names.
- Names required by Python or third party libraries are kept as they are.

## Testing

```bash
python tests/SmokeTest.py
```

## Responsible Use

Use the security tools only on systems you own or have written permission to test.
You are responsible for complying with applicable laws.

<p align="center">
    &copy;
    Copyright 2023-2026 
    <a href="https://github.com/matrixtm26">@MatrixTM26</a>
    &nbsp;
    &middot;
    &nbsp;
    All right reserved.
    <br>
    Licensed under
    &nbsp;
    <a href="./LICENSE">AGPL-V3</a>
</p>

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
