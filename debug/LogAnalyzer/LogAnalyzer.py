import argparse
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Summarize log levels, addresses, HTTP status codes, and failed logins"


class LogAnalyzer:
    Level = re.compile(
        r"\b(CRITICAL|FATAL|ERROR|WARNING|WARN|INFO|DEBUG)\b", re.IGNORECASE
    )
    Address = re.compile(
        r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"
    )
    Status = re.compile(r'HTTP/[0-9.]{1,3}" (\d{3})\b')
    Failure = re.compile(
        r"failed password|authentication failure|invalid user|login failed",
        re.IGNORECASE,
    )

    @classmethod
    def Analyze(Class, Lines, Filter=None, Top=10):
        Levels = collections.Counter()
        Addresses = collections.Counter()
        Statuses = collections.Counter()
        Failures = collections.Counter()
        Total = 0
        for Line in Lines:
            if Filter and not Filter.search(Line):
                continue
            Total += 1
            LevelMatch = Class.Level.search(Line)
            if LevelMatch:
                Levels[LevelMatch.group(1).upper().replace("WARNING", "WARN")] += 1
            Found = Class.Address.findall(Line)
            Addresses.update(Found)
            StatusMatch = Class.Status.search(Line)
            if StatusMatch:
                Statuses[StatusMatch.group(1)] += 1
            if Class.Failure.search(Line):
                Failures[Found[0] if Found else "UnknownSource"] += 1
        return {
            "MatchedLines": Total,
            "Levels": dict(Levels.most_common()),
            "TopAddresses": dict(Addresses.most_common(Top)),
            "StatusCodes": dict(Statuses.most_common(Top)),
            "FailedLogins": dict(Failures.most_common(Top)),
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("--File", help="Log file, standard input is used when omitted")
    Parser.add_argument(
        "--Pattern", help="Only analyze lines matching this regular expression"
    )
    Parser.add_argument("--Top", type=Application.BoundedInteger(1, 1000), default=10)
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    try:
        Filter = re.compile(Arguments.Pattern) if Arguments.Pattern else None
    except re.error as Error:
        raise ToolkitError(f"Invalid regular expression: {Error}")
    if Arguments.File:
        with open(Arguments.File, encoding="utf-8", errors="replace") as Stream:
            Result = LogAnalyzer.Analyze(Stream, Filter, Arguments.Top)
    elif sys.stdin is not None and not sys.stdin.isatty():
        Lines = (Line.decode("utf-8", "replace") for Line in sys.stdin.buffer)
        Result = LogAnalyzer.Analyze(Lines, Filter, Arguments.Top)
    else:
        raise ToolkitError("Provide --File or pipe a log into standard input")
    Console.WriteRecord(Result, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
