import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, OutputTarget, ToolkitError

Description = "Manage and debug your Android devices remotely through ADB"


class AndroidDebugBridgeRemote:
    Properties = {
        "Manufacturer": "ro.product.manufacturer",
        "Model": "ro.product.model",
        "AndroidVersion": "ro.build.version.release",
        "SoftwareDevelopmentKit": "ro.build.version.sdk",
        "SecurityPatch": "ro.build.version.security_patch",
        "Architecture": "ro.product.cpu.abi",
    }

    def __init__(Self, Serial=None):
        Self.Binary = shutil.which("adb")
        if Self.Binary is None:
            raise ToolkitError(
                "adb not found, install Android platform tools (Termux: pkg install android-tools)"
            )
        Self.Selector = ["-s", Serial] if Serial else []

    def Execute(Self, Arguments, Timeout=60):
        try:
            Result = subprocess.run(
                [Self.Binary, *Self.Selector, *Arguments],
                capture_output=True,
                timeout=Timeout,
            )
        except subprocess.TimeoutExpired:
            raise ToolkitError(f"adb did not answer within {Timeout} seconds")
        if Result.returncode != 0:
            Message = (
                (Result.stderr or Result.stdout).decode("utf-8", "replace").strip()
            )
            raise ToolkitError(Message or f"adb exited with status {Result.returncode}")
        return Result.stdout

    def Text(Self, Arguments, Timeout=60):
        return Self.Execute(Arguments, Timeout).decode("utf-8", "replace").strip()

    def Connection(Self, Arguments):
        Answer = Self.Text(Arguments)
        if any(Word in Answer.lower() for Word in ("failed", "cannot", "unable")):
            raise ToolkitError(Answer)
        return Answer

    def Information(Self):
        return {
            Label: Self.Text(["shell", "getprop", Property])
            for Label, Property in Self.Properties.items()
        }

    def Screenshot(Self):
        Image = Self.Execute(["exec-out", "screencap", "-p"])
        if not Image.startswith(b"\x89PNG"):
            raise ToolkitError("The device did not return a PNG image")
        return Image

    def Logcat(Self, Lines, Filters):
        return Self.Execute(["logcat", "-d", "-t", str(Lines), *Filters])


def BuildParser():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("--Serial", help="Target device serial or address")
    Commands = Parser.add_subparsers(dest="Command", required=True)
    Commands.add_parser("Devices")
    Pair = Commands.add_parser("Pair")
    Pair.add_argument("Address", help="Host:Port from the wireless debugging screen")
    Pair.add_argument("Code", help="Six digit pairing code")
    Commands.add_parser("Connect").add_argument("Address")
    Commands.add_parser("Disconnect").add_argument("Address", nargs="?")
    Wireless = Commands.add_parser("EnableWireless")
    Wireless.add_argument(
        "--Port", type=Application.BoundedInteger(1024, 65535), default=5555
    )
    Commands.add_parser("Information")
    OutputTarget.AddArguments(Commands.add_parser("Screenshot"))
    Logcat = Commands.add_parser("Logcat")
    Logcat.add_argument(
        "--Lines", type=Application.BoundedInteger(1, 100000), default=200
    )
    Logcat.add_argument(
        "--Filter",
        action="append",
        default=[],
        help="Logcat filter such as ActivityManager:I",
    )
    OutputTarget.AddArguments(Logcat)
    Commands.add_parser("Install").add_argument("Package")
    Commands.add_parser("Shell").add_argument("Remainder", nargs=argparse.REMAINDER)
    return Parser


def Main():
    Arguments = BuildParser().parse_args()
    Bridge = AndroidDebugBridgeRemote(Arguments.Serial)
    Command = Arguments.Command
    if getattr(Arguments, "Address", None) and Arguments.Address.startswith("-"):
        raise ToolkitError("Address must not start with a dash")
    if Command == "Devices":
        print(Bridge.Text(["devices", "-l"]))
    elif Command == "Pair":
        print(Bridge.Connection(["pair", Arguments.Address, Arguments.Code]))
    elif Command == "Connect":
        print(Bridge.Connection(["connect", Arguments.Address]))
    elif Command == "Disconnect":
        print(
            Bridge.Text(
                ["disconnect", *([Arguments.Address] if Arguments.Address else [])]
            )
        )
    elif Command == "EnableWireless":
        print(Bridge.Text(["tcpip", str(Arguments.Port)]))
    elif Command == "Information":
        Console.WriteRecord(Bridge.Information())
    elif Command == "Screenshot":
        if not Arguments.Output:
            raise ToolkitError(
                "Screenshot requires --Output, for example --Output screen.png"
            )
        OutputTarget.WriteBytes(Bridge.Screenshot(), Arguments.Output, Arguments.Force)
    elif Command == "Logcat":
        OutputTarget.WriteBytes(
            Bridge.Logcat(Arguments.Lines, Arguments.Filter),
            Arguments.Output,
            Arguments.Force,
        )
    elif Command == "Install":
        if not Path(Arguments.Package).is_file():
            raise ToolkitError(f"Package file not found: {Arguments.Package}")
        print(Bridge.Text(["install", "-r", Arguments.Package], Timeout=600))
    else:
        if not Arguments.Remainder:
            raise ToolkitError(
                "Provide a command, for example: Shell getprop ro.product.model"
            )
        print(Bridge.Text(["shell", *Arguments.Remainder], Timeout=300))


if __name__ == "__main__":
    Application.Run(Main)
