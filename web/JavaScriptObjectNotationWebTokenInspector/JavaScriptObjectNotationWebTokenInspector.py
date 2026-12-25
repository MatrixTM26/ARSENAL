import argparse
import base64
import datetime
import hashlib
import hmac
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, InputSource, ToolkitError

Description = "Decode JSON Web Tokens, check time claims, and verify HMAC signatures"


class JavaScriptObjectNotationWebTokenInspector:
    Algorithms = {
        "HS256": hashlib.sha256,
        "HS384": hashlib.sha384,
        "HS512": hashlib.sha512,
    }
    TimeClaims = {"iat": "IssuedAt", "nbf": "NotBefore", "exp": "ExpiresAt"}

    @staticmethod
    def DecodeSegment(Segment):
        return base64.urlsafe_b64decode(Segment + "=" * (-len(Segment) % 4))

    @classmethod
    def DecodeObject(Class, Segment, Label):
        Value = json.loads(Class.DecodeSegment(Segment).decode("utf-8"))
        if not isinstance(Value, dict):
            raise ToolkitError(f"{Label} is not a JSON object")
        return Value

    @classmethod
    def Inspect(Class, Token, Secret=None):
        Segments = Token.strip().split(".")
        if len(Segments) != 3:
            raise ToolkitError(
                "Expected a signed token with three dot separated segments"
            )
        Header = Class.DecodeObject(Segments[0], "Header")
        Payload = Class.DecodeObject(Segments[1], "Payload")
        Algorithm = str(Header.get("alg", ""))
        Warnings = []
        Times = {}
        if Algorithm.lower() == "none" or not Segments[2]:
            Warnings.append("Token is unsigned, a server must reject it")
        Current = datetime.datetime.now(datetime.timezone.utc)
        Epoch = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
        for Claim, Label in Class.TimeClaims.items():
            Value = Payload.get(Claim)
            if isinstance(Value, (int, float)) and not isinstance(Value, bool):
                Moment = Epoch + datetime.timedelta(seconds=Value)
                Times[Label] = Moment.isoformat()
                if Claim == "exp" and Moment <= Current:
                    Warnings.append("Token has expired")
                if Claim == "nbf" and Moment > Current:
                    Warnings.append("Token is not valid yet")
        if "exp" not in Payload:
            Warnings.append("Token has no expiry claim")
        Signature = "NotChecked"
        if Secret:
            if Algorithm not in Class.Algorithms:
                Signature = "UnsupportedAlgorithm"
            else:
                Message = f"{Segments[0]}.{Segments[1]}".encode("ascii")
                Expected = hmac.new(
                    Secret, Message, Class.Algorithms[Algorithm]
                ).digest()
                Valid = hmac.compare_digest(Expected, Class.DecodeSegment(Segments[2]))
                Signature = "Valid" if Valid else "Invalid"
        return {
            "Header": Header,
            "Payload": Payload,
            "Times": Times,
            "Signature": Signature,
            "Warnings": Warnings,
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument(
        "--SecretVariable", help="Environment variable that holds the HMAC secret"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    InputSource.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Secret = None
    if Arguments.SecretVariable:
        Secret = os.environ.get(Arguments.SecretVariable, "").encode("utf-8")
        if not Secret:
            raise ToolkitError(
                f"Environment variable {Arguments.SecretVariable} is empty or missing"
            )
    Result = JavaScriptObjectNotationWebTokenInspector.Inspect(
        InputSource.ReadText(Arguments), Secret
    )
    Console.WriteRecord(Result, Arguments.Structured)
    return 1 if Result["Signature"] == "Invalid" else 0


if __name__ == "__main__":
    Application.Run(Main)
