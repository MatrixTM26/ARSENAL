import argparse
import base64
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, InputSource, OutputTarget

Description = "Encode and decode Base16, Base32, Base64, web-safe Base64, and Base85"


class BaseEncoder:
    Encoders = {
        "Base16": base64.b16encode,
        "Base32": base64.b32encode,
        "Base64": base64.b64encode,
        "Base64WebSafe": base64.urlsafe_b64encode,
        "Base85": base64.b85encode,
    }

    @classmethod
    def Encode(Class, Scheme, Data):
        return Class.Encoders[Scheme](Data)

    @staticmethod
    def Decode(Scheme, Data):
        Compact = b"".join(Data.split())
        if Scheme == "Base16":
            return base64.b16decode(Compact, casefold=True)
        if Scheme == "Base32":
            return base64.b32decode(Compact + b"=" * (-len(Compact) % 8), casefold=True)
        if Scheme == "Base85":
            return base64.b85decode(Compact)
        Alternative = b"-_" if Scheme == "Base64WebSafe" else None
        return base64.b64decode(
            Compact + b"=" * (-len(Compact) % 4), altchars=Alternative, validate=True
        )


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Encode", "Decode"])
    Parser.add_argument(
        "--Scheme", choices=list(BaseEncoder.Encoders), default="Base64"
    )
    InputSource.AddArguments(Parser)
    OutputTarget.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Action = BaseEncoder.Encode if Arguments.Command == "Encode" else BaseEncoder.Decode
    Result = Action(Arguments.Scheme, InputSource.ReadBytes(Arguments))
    OutputTarget.WriteBytes(Result, Arguments.Output, Arguments.Force)


if __name__ == "__main__":
    Application.Run(Main)
