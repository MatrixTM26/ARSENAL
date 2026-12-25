import argparse
import concurrent.futures
import socket
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Multithreaded TCP connect port scanner with optional banner grabbing"


class PortScanner:
    CommonPorts = "21,22,23,25,53,80,110,135,139,143,443,445,993,995,1433,1521,3306,3389,5432,5555,5900,6379,8000,8080,8443,9200,27017"

    def __init__(Self, Target, Timeout=1.0, GrabBanner=False):
        try:
            Answer = socket.getaddrinfo(Target, None, type=socket.SOCK_STREAM)[0]
        except socket.gaierror as Error:
            raise ToolkitError(f"Cannot resolve {Target}: {Error}")
        Self.Family = Answer[0]
        Self.SocketAddress = Answer[4]
        Self.Timeout = Timeout
        Self.GrabBanner = GrabBanner

    @staticmethod
    def ParsePorts(Specification):
        Ports = set()
        for Part in Specification.split(","):
            Start, Separator, End = Part.strip().partition("-")
            First = int(Start)
            Last = int(End) if Separator else First
            if not 1 <= First <= Last <= 65535:
                raise ToolkitError(f"Invalid port range: {Part}")
            Ports.update(range(First, Last + 1))
        return sorted(Ports)

    @staticmethod
    def ServiceName(Port):
        try:
            return socket.getservbyport(Port, "tcp")
        except OSError:
            return "unknown"

    def Probe(Self, Port):
        Endpoint = (Self.SocketAddress[0], Port, *Self.SocketAddress[2:])
        try:
            with socket.socket(Self.Family, socket.SOCK_STREAM) as Connection:
                Connection.settimeout(Self.Timeout)
                Connection.connect(Endpoint)
                Banner = ""
                if Self.GrabBanner:
                    try:
                        Banner = Connection.recv(128).decode("utf-8", "replace").strip()
                    except OSError:
                        Banner = ""
                return Port, "Open", Banner
        except ConnectionRefusedError:
            return Port, "Closed", ""
        except socket.timeout:
            return Port, "Filtered", ""
        except OSError:
            return Port, "Error", ""

    def Scan(Self, Ports, Workers=100):
        with concurrent.futures.ThreadPoolExecutor(max_workers=Workers) as Executor:
            return list(Executor.map(Self.Probe, Ports))


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument(
        "Target", help="Host name or address you are authorized to test"
    )
    Parser.add_argument(
        "--Ports", default=PortScanner.CommonPorts, help="Example: 22,80,8000-8100"
    )
    Parser.add_argument("--Timeout", type=float, default=1.0)
    Parser.add_argument(
        "--Workers", type=Application.BoundedInteger(1, 500), default=100
    )
    Parser.add_argument(
        "--Banner", action="store_true", help="Read the greeting sent by open services"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    if not 0 < Arguments.Timeout <= 60:
        raise ToolkitError("Timeout must be greater than 0 and at most 60 seconds")
    Scanner = PortScanner(Arguments.Target, Arguments.Timeout, Arguments.Banner)
    Results = Scanner.Scan(PortScanner.ParsePorts(Arguments.Ports), Arguments.Workers)
    OpenPorts = []
    for Port, State, Banner in Results:
        if State == "Open":
            Entry = {"Port": Port, "Service": PortScanner.ServiceName(Port)}
            if Arguments.Banner:
                Entry["Banner"] = Banner
            OpenPorts.append(Entry)
    Summary = {
        "Target": Arguments.Target,
        "Address": Scanner.SocketAddress[0],
        "Scanned": len(Results),
        "Closed": sum(State == "Closed" for Port, State, Banner in Results),
        "Filtered": sum(State == "Filtered" for Port, State, Banner in Results),
        "Errors": sum(State == "Error" for Port, State, Banner in Results),
        "OpenPorts": OpenPorts,
    }
    Console.WriteRecord(Summary, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
