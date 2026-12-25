import argparse
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, InputSource

Description = "Encode, decode, and dissect web addresses (URL)"


class UniformResourceLocatorEncoder:
    @staticmethod
    def Encode(Text, Safe="", Plus=False):
        Function = urllib.parse.quote_plus if Plus else urllib.parse.quote
        return Function(Text, safe=Safe)

    @staticmethod
    def Decode(Text, Plus=False):
        Function = urllib.parse.unquote_plus if Plus else urllib.parse.unquote
        return Function(Text)

    @staticmethod
    def Parse(Text):
        Parts = urllib.parse.urlsplit(Text)
        return {
            "Scheme": Parts.scheme,
            "Host": Parts.hostname,
            "Port": Parts.port,
            "Username": Parts.username,
            "PasswordPresent": Parts.password is not None,
            "Path": Parts.path,
            "Fragment": Parts.fragment or None,
            "Query": [
                {"Name": Name, "Value": Value}
                for Name, Value in urllib.parse.parse_qsl(
                    Parts.query, keep_blank_values=True
                )
            ],
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Encode", "Decode", "Parse"])
    Parser.add_argument("--Safe", default="", help="Characters left unencoded")
    Parser.add_argument(
        "--Plus", action="store_true", help="Treat spaces as + (form encoding)"
    )
    Parser.add_argument(
        "--Structured", action="store_true", help="Print JSON output for Parse"
    )
    InputSource.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Text = InputSource.ReadText(Arguments)
    if Arguments.Command == "Encode":
        print(
            UniformResourceLocatorEncoder.Encode(Text, Arguments.Safe, Arguments.Plus)
        )
    elif Arguments.Command == "Decode":
        print(UniformResourceLocatorEncoder.Decode(Text, Arguments.Plus))
    else:
        Console.WriteRecord(
            UniformResourceLocatorEncoder.Parse(Text.strip()), Arguments.Structured
        )


if __name__ == "__main__":
    Application.Run(Main)
