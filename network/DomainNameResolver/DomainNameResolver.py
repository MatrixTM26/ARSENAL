import argparse
import ipaddress
import json
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Resolve host names, reverse addresses, and query DNS records"


class DomainNameResolver:
    RecordTypes = {
        "A": 1,
        "AAAA": 28,
        "CNAME": 5,
        "MX": 15,
        "NS": 2,
        "TXT": 16,
        "SOA": 6,
        "CAA": 257,
    }
    Endpoint = "https://cloudflare-dns.com/dns-query"

    @staticmethod
    def Lookup(Name):
        try:
            Answers = socket.getaddrinfo(Name, None, type=socket.SOCK_STREAM)
        except socket.gaierror as Error:
            raise ToolkitError(f"Cannot resolve {Name}: {Error}")
        return sorted({Answer[4][0] for Answer in Answers})

    @staticmethod
    def Reverse(Address):
        ipaddress.ip_address(Address)
        try:
            Host, Aliases, Addresses = socket.gethostbyaddr(Address)
        except OSError as Error:
            raise ToolkitError(f"No reverse record for {Address}: {Error}")
        return [Host, *Aliases]

    @classmethod
    def Records(Class, Name, RecordType, Timeout=10):
        Query = urllib.parse.urlencode({"name": Name, "type": RecordType})
        Request = urllib.request.Request(
            f"{Class.Endpoint}?{Query}", headers={"Accept": "application/dns-json"}
        )
        try:
            with urllib.request.urlopen(Request, timeout=Timeout) as Response:
                Body = json.load(Response)
        except urllib.error.URLError as Error:
            raise ToolkitError(f"Query failed: {Error.reason}")
        if Body.get("Status") != 0:
            raise ToolkitError(f"Server returned DNS status {Body.get('Status')}")
        return [
            {"Value": Answer.get("data"), "TimeToLive": Answer.get("TTL")}
            for Answer in Body.get("Answer", [])
            if Answer.get("type") == Class.RecordTypes[RecordType]
        ]


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Command", choices=["Lookup", "Reverse", "Records"])
    Parser.add_argument("Name", help="Host name, or address for Reverse")
    Parser.add_argument(
        "--Type", choices=list(DomainNameResolver.RecordTypes), default="A"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    if Arguments.Command == "Lookup":
        Answers = DomainNameResolver.Lookup(Arguments.Name)
    elif Arguments.Command == "Reverse":
        Answers = DomainNameResolver.Reverse(Arguments.Name)
    else:
        Answers = DomainNameResolver.Records(Arguments.Name, Arguments.Type)
    Console.WriteRecord(
        {"Query": Arguments.Name, "Answers": Answers}, Arguments.Structured
    )
    return 0 if Answers else 1


if __name__ == "__main__":
    Application.Run(Main)
