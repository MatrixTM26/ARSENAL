import argparse
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Convert between Unix timestamps and ISO 8601 date and time"


class TimestampConverter:
    Epoch = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)

    @classmethod
    def FromUnix(Class, Value):
        Seconds = Value / 1000 if abs(Value) >= 100_000_000_000 else Value
        return Class.Epoch + datetime.timedelta(seconds=Seconds)

    @staticmethod
    def FromText(Text):
        Normalized = Text[:-1] + "+00:00" if Text.endswith(("Z", "z")) else Text
        Moment = datetime.datetime.fromisoformat(Normalized)
        return Moment if Moment.tzinfo else Moment.astimezone()

    @classmethod
    def Describe(Class, Moment):
        Universal = Moment.astimezone(datetime.timezone.utc)
        Seconds = (Universal - Class.Epoch).total_seconds()
        return {
            "Universal": Universal.isoformat(),
            "Local": Universal.astimezone().isoformat(),
            "Unix": int(Seconds // 1),
            "UnixMilliseconds": int(Seconds * 1000 // 1),
            "Weekday": Universal.strftime("%A"),
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Now", "FromUnix", "ToUnix"])
    Parser.add_argument(
        "Value", nargs="?", help="Timestamp, or date such as 2026-12-25T10:00:00+07:00"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    if Arguments.Command == "Now":
        Moment = datetime.datetime.now(datetime.timezone.utc)
    elif Arguments.Value is None:
        raise ToolkitError(f"{Arguments.Command} requires a value")
    elif Arguments.Command == "FromUnix":
        Moment = TimestampConverter.FromUnix(float(Arguments.Value))
    else:
        Moment = TimestampConverter.FromText(Arguments.Value)
    Console.WriteRecord(TimestampConverter.Describe(Moment), Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
