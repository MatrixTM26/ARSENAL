import argparse
import json
import os
import sys
from pathlib import Path


class ToolkitError(Exception):
    pass


class Console:
    @staticmethod
    def Sanitize(Text):
        return "".join(
            Character
            if Character.isprintable() or Character == "\t"
            else repr(Character)[1:-1]
            for Character in Text
        )

    @classmethod
    def Scalar(Class, Value):
        if Value is None or Value == [] or Value == {}:
            return "NotAvailable"
        if isinstance(Value, bool):
            return "Yes" if Value else "No"
        return Class.Sanitize(str(Value))

    @classmethod
    def Render(Class, Value, Depth=0):
        Indent = "  " * Depth
        if isinstance(Value, dict):
            Width = max((len(str(Key)) for Key in Value), default=0)
            for Key, Item in Value.items():
                Label = Class.Sanitize(str(Key))
                if isinstance(Item, (dict, list)) and Item:
                    print(f"{Indent}{Label}:")
                    Class.Render(Item, Depth + 1)
                else:
                    print(f"{Indent}{Label.ljust(Width)} : {Class.Scalar(Item)}")
        else:
            for Item in Value:
                if isinstance(Item, dict):
                    print(
                        Indent
                        + "- "
                        + " | ".join(
                            f"{Key}={Class.Scalar(Inner)}"
                            for Key, Inner in Item.items()
                        )
                    )
                else:
                    print(f"{Indent}- {Class.Scalar(Item)}")

    @classmethod
    def WriteRecord(Class, Record, Structured=False):
        if Structured:
            print(json.dumps(Record, indent=2, default=str))
        else:
            Class.Render(Record)


class InputSource:
    @staticmethod
    def AddArguments(Parser):
        Group = Parser.add_mutually_exclusive_group()
        Group.add_argument("--Text", help="Inline text input")
        Group.add_argument("--File", help="Read input from a file")

    @staticmethod
    def ReadBytes(Arguments):
        if Arguments.Text is not None:
            return Arguments.Text.encode("utf-8", "surrogateescape")
        if Arguments.File:
            return Path(Arguments.File).read_bytes()
        if sys.stdin is not None and not sys.stdin.isatty():
            return sys.stdin.buffer.read()
        raise ToolkitError("Provide --Text, --File, or pipe data into standard input")

    @classmethod
    def ReadText(Class, Arguments):
        try:
            Content = Class.ReadBytes(Arguments).decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ToolkitError("Input is not valid UTF-8 text")
        return Content if Arguments.Text is not None else Content.rstrip("\r\n")


class OutputTarget:
    @staticmethod
    def AddArguments(Parser):
        Parser.add_argument("--Output", help="Write the result to a file")
        Parser.add_argument(
            "--Force", action="store_true", help="Overwrite an existing output file"
        )

    @staticmethod
    def WriteBytes(Data, Destination=None, Force=False):
        if Destination:
            FilePath = Path(Destination)
            if FilePath.exists() and not Force:
                raise ToolkitError(
                    f"{FilePath} already exists, pass --Force to overwrite it"
                )
            FilePath.write_bytes(Data)
            print(f"Saved {len(Data)} bytes to {FilePath}", file=sys.stderr)
            return
        sys.stdout.flush()
        sys.stdout.buffer.write(Data)
        if sys.stdout.isatty() and not Data.endswith(b"\n"):
            sys.stdout.buffer.write(b"\n")
        sys.stdout.buffer.flush()


class Application:
    @staticmethod
    def BoundedInteger(Minimum, Maximum):
        def Integer(Value):
            Number = int(Value)
            if not Minimum <= Number <= Maximum:
                raise argparse.ArgumentTypeError(
                    f"value must be between {Minimum} and {Maximum}"
                )
            return Number

        return Integer

    @staticmethod
    def Fail(Message):
        print(f"Error: {Console.Sanitize(Message)}", file=sys.stderr)
        return 1

    @classmethod
    def Run(Class, Main):
        for Stream in (sys.stdout, sys.stderr):
            if hasattr(Stream, "reconfigure"):
                Stream.reconfigure(encoding="utf-8", errors="replace")
        try:
            Status = Main()
            sys.stdout.flush()
        except ToolkitError as Error:
            Status = Class.Fail(str(Error))
        except BrokenPipeError:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
            Status = 0
        except (OSError, ValueError, OverflowError) as Error:
            Status = Class.Fail(
                str(Error)
                if isinstance(Error, ValueError)
                else f"{type(Error).__name__}: {Error}"
            )
        except KeyboardInterrupt:
            Status = 130
        sys.exit(Status or 0)
