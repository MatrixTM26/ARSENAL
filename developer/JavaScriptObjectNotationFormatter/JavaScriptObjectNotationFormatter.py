import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, InputSource, OutputTarget, ToolkitError

Description = "Format, minify, and strictly validate JSON documents"


class JavaScriptObjectNotationFormatter:
    @staticmethod
    def RejectConstant(Value):
        raise ToolkitError(f"{Value} is not valid JSON")

    @staticmethod
    def RejectDuplicates(Pairs):
        Result = {}
        for Key, Value in Pairs:
            if Key in Result:
                raise ToolkitError(f"Duplicate key: {Key}")
            Result[Key] = Value
        return Result

    @classmethod
    def Load(Class, Text):
        try:
            return json.loads(
                Text,
                parse_constant=Class.RejectConstant,
                object_pairs_hook=Class.RejectDuplicates,
            )
        except json.JSONDecodeError as Error:
            raise ToolkitError(
                f"Line {Error.lineno}, column {Error.colno}: {Error.msg}"
            )

    @staticmethod
    def Format(Value, Indent=2, SortKeys=False):
        return json.dumps(Value, indent=Indent, sort_keys=SortKeys, ensure_ascii=False)

    @staticmethod
    def Minify(Value, SortKeys=False):
        return json.dumps(
            Value, separators=(",", ":"), sort_keys=SortKeys, ensure_ascii=False
        )


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Format", "Minify", "Validate"])
    Parser.add_argument("--Indent", type=Application.BoundedInteger(1, 8), default=2)
    Parser.add_argument("--SortKeys", action="store_true")
    InputSource.AddArguments(Parser)
    OutputTarget.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Value = JavaScriptObjectNotationFormatter.Load(InputSource.ReadText(Arguments))
    if Arguments.Command == "Validate":
        print("Valid")
        return
    if Arguments.Command == "Format":
        Result = JavaScriptObjectNotationFormatter.Format(
            Value, Arguments.Indent, Arguments.SortKeys
        )
    else:
        Result = JavaScriptObjectNotationFormatter.Minify(Value, Arguments.SortKeys)
    OutputTarget.WriteBytes(
        f"{Result}\n".encode("utf-8"), Arguments.Output, Arguments.Force
    )


if __name__ == "__main__":
    Application.Run(Main)
