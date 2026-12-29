# DataEncryptor

Encrypt and decrypt text or files with AES-256-GCM and a Scrypt password key.

## Requirements

Python 3.8+ and `cryptography` (Termux: `pkg install python-cryptography`).

## Usage

Run from the repository root.

Encrypt a file (password is prompted):

```bash
python crypto/DataEncryptor/DataEncryptor.py Encrypt --File sample.bin --Output sample.encrypted
```

Decrypt:

```bash
python crypto/DataEncryptor/DataEncryptor.py Decrypt --File sample.encrypted --Output recovered.bin
```

Encrypt text to Base64:

```bash
python crypto/DataEncryptor/DataEncryptor.py Encrypt --Text "secret message" --Armor
```

Non interactive use:

```bash
python crypto/DataEncryptor/DataEncryptor.py Encrypt --File sample.bin --Output backup.encrypted --PasswordVariable ArsenalPassword
```

## Notes

- AES-256-GCM with a Scrypt derived key (N=32768, r=8, p=1), random salt and nonce per message.
- The password is never accepted as a command line value, to keep it out of shell history.
- Data is processed in memory. There is no password recovery.

Run with `--help` to see every option.

## Contact

[CONTACT](mailto:anonymous.matrixtm26.dev@gmail.com)
