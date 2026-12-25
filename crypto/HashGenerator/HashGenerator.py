import argparse
import hashlib
import hmac
import io
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, InputSource, ToolkitError

Description = "Generate and verify file or text hashes, including keyed HMAC"


class HashGenerator:
    Algorithms = {
        "Md5": "md5",
        "Sha1": "sha1",
        "Sha256": "sha256",
        "Sha384": "sha384",
        "Sha512": "sha512",
        "Sha3Bits256": "sha3_256",
        "Blake2b": "blake2b",
    }

    @classmethod
    def Digest(Class, Stream, Names, Key=None):
        Hashers = {
            Name: hmac.new(Key, digestmod=Class.Algorithms[Name])
            if Key
            else hashlib.new(Class.Algorithms[Name])
            for Name in Names
        }
        for Chunk in iter(lambda: Stream.read(1024 * 1024), b""):
            for Hasher in Hashers.values():
                Hasher.update(Chunk)
        return {Name: Hasher.hexdigest() for Name, Hasher in Hashers.items()}


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Generate", "Verify"])
    Parser.add_argument(
        "--Algorithm", choices=[*HashGenerator.Algorithms, "All"], default="Sha256"
    )
    Parser.add_argument("--Expected", help="Expected hexadecimal digest for Verify")
    Parser.add_argument(
        "--KeyVariable", help="Environment variable that holds the HMAC key"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    InputSource.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Key = None
    if Arguments.KeyVariable:
        Key = os.environ.get(Arguments.KeyVariable, "").encode("utf-8")
        if not Key:
            raise ToolkitError(
                f"Environment variable {Arguments.KeyVariable} is empty or missing"
            )
    Verifying = Arguments.Command == "Verify"
    if Verifying and (not Arguments.Expected or Arguments.Algorithm == "All"):
        raise ToolkitError("Verify requires --Expected and a single --Algorithm")
    Names = (
        list(HashGenerator.Algorithms)
        if Arguments.Algorithm == "All"
        else [Arguments.Algorithm]
    )
    if Arguments.File:
        with open(Arguments.File, "rb") as Stream:
            Digests = HashGenerator.Digest(Stream, Names, Key)
    else:
        Digests = HashGenerator.Digest(
            io.BytesIO(InputSource.ReadBytes(Arguments)), Names, Key
        )
    if not Verifying:
        Console.WriteRecord(Digests, Arguments.Structured)
        return 0
    Actual = Digests[Arguments.Algorithm]
    Matched = hmac.compare_digest(
        Actual.encode(), Arguments.Expected.strip().lower().encode()
    )
    Console.WriteRecord({"Matched": Matched, "Actual": Actual}, Arguments.Structured)
    return 0 if Matched else 1


if __name__ == "__main__":
    Application.Run(Main)
