import argparse
import mmap
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application

Description = "Extract readable strings and indicators from binary files"


class StringExtractor:
    Filters = {
        "UniformResourceLocator": re.compile(
            r"[A-Za-z][A-Za-z0-9+.\-]{1,20}://[^\s\"'<>]+"
        ),
        "InternetProtocolAddress": re.compile(
            r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"
        ),
        "Email": re.compile(
            r"[A-Za-z0-9._%+\-]{1,64}@[A-Za-z0-9.\-]{1,253}\.[A-Za-z]{2,24}"
        ),
    }

    @staticmethod
    def Extract(Data, MinimumLength=4, Encoding="All"):
        Patterns = []
        if Encoding in ("Ascii", "All"):
            Patterns.append((rb"[\x20-\x7e]{%d,}" % MinimumLength, "ascii"))
        if Encoding in ("Unicode", "All"):
            Patterns.append((rb"(?:[\x20-\x7e]\x00){%d,}" % MinimumLength, "utf-16-le"))
        for Pattern, Codec in Patterns:
            for Match in re.finditer(Pattern, Data):
                yield Match.start(), Match.group().decode(Codec)

    @classmethod
    def Apply(Class, Results, FilterName):
        if FilterName is None:
            yield from Results
            return
        for Offset, Text in Results:
            for Match in Class.Filters[FilterName].finditer(Text):
                yield Offset, Match.group()


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("--File", required=True)
    Parser.add_argument(
        "--MinimumLength", type=Application.BoundedInteger(2, 1024), default=4
    )
    Parser.add_argument(
        "--Encoding", choices=["Ascii", "Unicode", "All"], default="All"
    )
    Parser.add_argument("--Match", choices=list(StringExtractor.Filters))
    Parser.add_argument(
        "--Offsets", action="store_true", help="Show the byte offset of each string"
    )
    Parser.add_argument("--Unique", action="store_true", help="Hide repeated strings")
    Arguments = Parser.parse_args()
    Seen = set()
    with open(Arguments.File, "rb") as Stream:
        if os.fstat(Stream.fileno()).st_size == 0:
            return
        with mmap.mmap(Stream.fileno(), 0, access=mmap.ACCESS_READ) as Data:
            Results = StringExtractor.Extract(
                Data, Arguments.MinimumLength, Arguments.Encoding
            )
            for Offset, Text in StringExtractor.Apply(Results, Arguments.Match):
                if Arguments.Unique:
                    if Text in Seen:
                        continue
                    Seen.add(Text)
                print(f"{Offset:08x}  {Text}" if Arguments.Offsets else Text)


if __name__ == "__main__":
    Application.Run(Main)
