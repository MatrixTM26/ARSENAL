import argparse
import math
import secrets
import string
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application

Description = "Generate strong passwords, random tokens, and unique identifiers"


class SecretGenerator:
    Symbols = "!@#$%^&*()-_=+[]{};:,.?"

    @classmethod
    def Groups(Class, IncludeSymbols):
        Groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
        return Groups + [Class.Symbols] if IncludeSymbols else Groups

    @classmethod
    def Password(Class, Length, IncludeSymbols=True):
        Groups = Class.Groups(IncludeSymbols)
        Alphabet = "".join(Groups)
        while True:
            Candidate = "".join(secrets.choice(Alphabet) for Position in range(Length))
            if all(
                any(Character in Group for Character in Candidate) for Group in Groups
            ):
                return Candidate

    @classmethod
    def Entropy(Class, Length, IncludeSymbols=True):
        return Length * math.log2(len("".join(Class.Groups(IncludeSymbols))))


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Password", "Token", "Identifier"])
    Parser.add_argument(
        "--Length",
        type=Application.BoundedInteger(8, 512),
        default=20,
        help="Password length",
    )
    Parser.add_argument(
        "--Bytes",
        type=Application.BoundedInteger(8, 1024),
        default=32,
        help="Token size",
    )
    Parser.add_argument(
        "--Format", choices=["Hexadecimal", "Base64WebSafe"], default="Hexadecimal"
    )
    Parser.add_argument("--Count", type=Application.BoundedInteger(1, 1000), default=1)
    Parser.add_argument("--NoSymbols", action="store_true")
    Arguments = Parser.parse_args()
    IncludeSymbols = not Arguments.NoSymbols
    for Position in range(Arguments.Count):
        if Arguments.Command == "Password":
            print(SecretGenerator.Password(Arguments.Length, IncludeSymbols))
        elif Arguments.Command == "Identifier":
            print(uuid.uuid4())
        elif Arguments.Format == "Hexadecimal":
            print(secrets.token_hex(Arguments.Bytes))
        else:
            print(secrets.token_urlsafe(Arguments.Bytes))
    if Arguments.Command == "Password":
        print(
            f"EntropyBits: {SecretGenerator.Entropy(Arguments.Length, IncludeSymbols):.1f}",
            file=sys.stderr,
        )


if __name__ == "__main__":
    Application.Run(Main)
