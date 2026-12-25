import argparse
import base64
import getpass
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, InputSource, OutputTarget, ToolkitError

Description = (
    "Encrypt and decrypt text or files with AES-256-GCM and a Scrypt password key"
)


class DataEncryptor:
    Signature = b"ARSENAL1"
    SaltLength = 16
    NonceLength = 12
    TagLength = 16

    @staticmethod
    def LoadLibrary():
        try:
            from cryptography.exceptions import InvalidTag
            from cryptography.hazmat.primitives.ciphers.aead import AESGCM
            from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        except ImportError:
            raise ToolkitError(
                "Missing dependency, run: pip install cryptography (Termux: pkg install python-cryptography)"
            )
        return AESGCM, Scrypt, InvalidTag

    @classmethod
    def Encrypt(Class, Data, Password):
        AuthenticatedCipher, KeyDerivation, InvalidTag = Class.LoadLibrary()
        Salt = os.urandom(Class.SaltLength)
        Nonce = os.urandom(Class.NonceLength)
        Header = Class.Signature + Salt + Nonce
        Key = KeyDerivation(salt=Salt, length=32, n=2**15, r=8, p=1).derive(Password)
        return Header + AuthenticatedCipher(Key).encrypt(Nonce, Data, Header)

    @classmethod
    def Decrypt(Class, Data, Password):
        AuthenticatedCipher, KeyDerivation, InvalidTag = Class.LoadLibrary()
        if not Data.startswith(Class.Signature):
            try:
                Data = base64.b64decode(b"".join(Data.split()), validate=True)
            except ValueError:
                raise ToolkitError("Input was not produced by DataEncryptor")
        SaltEnd = len(Class.Signature) + Class.SaltLength
        HeaderEnd = SaltEnd + Class.NonceLength
        if (
            not Data.startswith(Class.Signature)
            or len(Data) < HeaderEnd + Class.TagLength
        ):
            raise ToolkitError(
                "Input was not produced by DataEncryptor or is truncated"
            )
        Salt = Data[len(Class.Signature) : SaltEnd]
        Nonce = Data[SaltEnd:HeaderEnd]
        Key = KeyDerivation(salt=Salt, length=32, n=2**15, r=8, p=1).derive(Password)
        try:
            return AuthenticatedCipher(Key).decrypt(
                Nonce, Data[HeaderEnd:], Data[:HeaderEnd]
            )
        except InvalidTag:
            raise ToolkitError("Wrong password or the data was modified")


def ReadPassword(VariableName, Confirm):
    if VariableName:
        Password = os.environ.get(VariableName, "")
    else:
        Password = getpass.getpass("Password: ")
        if Confirm and Password != getpass.getpass("Confirm password: "):
            raise ToolkitError("Passwords do not match")
    if not Password:
        raise ToolkitError("Password must not be empty")
    return Password.encode("utf-8")


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Encrypt", "Decrypt"])
    Parser.add_argument(
        "--PasswordVariable", help="Environment variable that holds the password"
    )
    Parser.add_argument(
        "--Armor", action="store_true", help="Produce Base64 text when encrypting"
    )
    InputSource.AddArguments(Parser)
    OutputTarget.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Data = InputSource.ReadBytes(Arguments)
    Encrypting = Arguments.Command == "Encrypt"
    Password = ReadPassword(Arguments.PasswordVariable, Encrypting)
    if Encrypting:
        Result = DataEncryptor.Encrypt(Data, Password)
        if Arguments.Armor:
            Result = base64.b64encode(Result)
    else:
        Result = DataEncryptor.Decrypt(Data, Password)
    OutputTarget.WriteBytes(Result, Arguments.Output, Arguments.Force)


if __name__ == "__main__":
    Application.Run(Main)
