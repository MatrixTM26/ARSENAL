import argparse
import platform
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = (
    "Show which ports are listening on this device and which process owns them"
)


class ListeningPortInspector:
    @staticmethod
    def Entry(Protocol, Endpoint, Process):
        Address, Separator, Port = Endpoint.rpartition(":")
        if not Separator or not Port.isdigit():
            return None
        return {
            "Protocol": Protocol.upper(),
            "Address": Address,
            "Port": int(Port),
            "Process": Process,
        }

    @classmethod
    def ParseSocketStatistics(Class, Output):
        for Line in Output.splitlines()[1:]:
            Columns = Line.split(None, 6)
            if len(Columns) >= 6:
                yield Class.Entry(
                    Columns[0], Columns[4], Columns[6] if len(Columns) > 6 else None
                )

    @classmethod
    def ParseOpenFiles(Class, Output):
        for Line in Output.splitlines()[1:]:
            Columns = Line.split()
            if len(Columns) >= 9 and "->" not in Columns[8]:
                yield Class.Entry(
                    Columns[7], Columns[8], f"{Columns[0]} pid={Columns[1]}"
                )

    @classmethod
    def ParseNetworkStatistics(Class, Output):
        for Line in Output.splitlines():
            Columns = Line.split()
            if (
                len(Columns) == 5
                and Columns[0] == "TCP"
                and Columns[2] in ("0.0.0.0:0", "[::]:0")
            ):
                yield Class.Entry("TCP", Columns[1], f"pid={Columns[4]}")
            elif len(Columns) == 4 and Columns[0] == "UDP":
                yield Class.Entry("UDP", Columns[1], f"pid={Columns[3]}")

    @classmethod
    def Strategy(Class):
        System = platform.system()
        if System == "Windows":
            return ["netstat", "-ano"], Class.ParseNetworkStatistics
        if System != "Darwin" and shutil.which("ss"):
            return ["ss", "-tulnp"], Class.ParseSocketStatistics
        if shutil.which("lsof"):
            return [
                "lsof",
                "-nP",
                "-iTCP",
                "-sTCP:LISTEN",
                "-iUDP",
            ], Class.ParseOpenFiles
        raise ToolkitError("Install ss (iproute2) or lsof to use this tool")

    @classmethod
    def Inspect(Class, Port=None):
        Command, Reader = Class.Strategy()
        Result = subprocess.run(
            Command, capture_output=True, text=True, errors="replace", timeout=60
        )
        Entries = [
            Entry
            for Entry in Reader(Result.stdout)
            if Entry and (Port is None or Entry["Port"] == Port)
        ]
        if not Entries and Result.stderr.strip():
            raise ToolkitError(f"{Command[0]} failed: {Result.stderr.strip()}")
        return sorted(Entries, key=lambda Entry: (Entry["Port"], Entry["Protocol"]))


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("--Port", type=Application.BoundedInteger(1, 65535))
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Entries = ListeningPortInspector.Inspect(Arguments.Port)
    Console.WriteRecord({"Listening": Entries}, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
