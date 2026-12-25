import argparse
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, InputSource, OutputTarget

Description = "Dump binary data as hexadecimal and restore it back"


class HexDumper:
    @staticmethod
    def Chunks(Stream, Offset, Length, Width):
        Stream.seek(Offset)
        Remaining = Length
        while Remaining is None or Remaining > 0:
            Chunk = Stream.read(Width if Remaining is None else min(Width, Remaining))
            if not Chunk:
                return
            if Remaining is not None:
                Remaining -= len(Chunk)
            yield Chunk

    @classmethod
    def Dump(Class, Stream, Offset=0, Length=None, Width=16):
        Position = Offset
        for Chunk in Class.Chunks(Stream, Offset, Length, Width):
            Hexadecimal = " ".join(f"{Byte:02x}" for Byte in Chunk)
            Printable = "".join(
                chr(Byte) if 32 <= Byte < 127 else "." for Byte in Chunk
            )
            yield f"{Position:08x}  {Hexadecimal.ljust(Width * 3 - 1)}  |{Printable}|"
            Position += len(Chunk)

    @staticmethod
    def Restore(Text):
        return bytes.fromhex("".join(Text.split()))


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Dump", "Restore"])
    Parser.add_argument(
        "--Offset", type=Application.BoundedInteger(0, 2**63 - 1), default=0
    )
    Parser.add_argument("--Length", type=Application.BoundedInteger(1, 2**63 - 1))
    Parser.add_argument("--Width", type=Application.BoundedInteger(1, 64), default=16)
    Parser.add_argument(
        "--Plain",
        action="store_true",
        help="Dump continuous hexadecimal without layout",
    )
    InputSource.AddArguments(Parser)
    OutputTarget.AddArguments(Parser)
    Arguments = Parser.parse_args()
    if Arguments.Command == "Restore":
        Data = HexDumper.Restore(InputSource.ReadText(Arguments))
        OutputTarget.WriteBytes(Data, Arguments.Output, Arguments.Force)
        return
    Stream = (
        open(Arguments.File, "rb")
        if Arguments.File
        else io.BytesIO(InputSource.ReadBytes(Arguments))
    )
    with Stream:
        if Arguments.Plain:
            Lines = [
                "".join(
                    Chunk.hex()
                    for Chunk in HexDumper.Chunks(
                        Stream, Arguments.Offset, Arguments.Length, 65536
                    )
                )
            ]
        else:
            Lines = HexDumper.Dump(
                Stream, Arguments.Offset, Arguments.Length, Arguments.Width
            )
        if Arguments.Output:
            Content = "".join(f"{Line}\n" for Line in Lines).encode("ascii")
            OutputTarget.WriteBytes(Content, Arguments.Output, Arguments.Force)
        else:
            for Line in Lines:
                print(Line)


if __name__ == "__main__":
    Application.Run(Main)
