import argparse
import ipaddress
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console

Description = "Calculate IPv4 and IPv6 subnet boundaries, splits, and membership"


class SubnetCalculator:
    @staticmethod
    def Summarize(Notation):
        Network = ipaddress.ip_network(Notation, strict=False)
        Reserved = Network.version == 4 and Network.prefixlen < 31
        First = Network.network_address + (1 if Reserved else 0)
        Last = Network.broadcast_address - (1 if Reserved else 0)
        Summary = {
            "Version": Network.version,
            "Network": str(Network),
            "Netmask": str(Network.netmask),
            "Wildcard": str(Network.hostmask),
            "FirstHost": str(First),
            "LastHost": str(Last),
            "UsableHosts": Network.num_addresses - (2 if Reserved else 0),
            "TotalAddresses": Network.num_addresses,
            "Private": Network.is_private,
        }
        if Network.version == 4:
            Summary["Broadcast"] = str(Network.broadcast_address)
        return Summary

    @staticmethod
    def Split(Notation, Prefix, Limit=256):
        Network = ipaddress.ip_network(Notation, strict=False)
        Subnets = Network.subnets(new_prefix=Prefix)
        Listed = [str(Subnet) for Subnet in itertools.islice(Subnets, Limit)]
        return 2 ** (Prefix - Network.prefixlen), Listed


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Notation", help="Example: 192.168.1.10/24")
    Parser.add_argument("--Split", type=int, help="New prefix length")
    Parser.add_argument(
        "--Contains", help="Check whether an address belongs to the network"
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Result = SubnetCalculator.Summarize(Arguments.Notation)
    if Arguments.Split is not None:
        Result["SubnetCount"], Result["Subnets"] = SubnetCalculator.Split(
            Arguments.Notation, Arguments.Split
        )
    if Arguments.Contains:
        Result["Contains"] = ipaddress.ip_address(
            Arguments.Contains
        ) in ipaddress.ip_network(Result["Network"])
    Console.WriteRecord(Result, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
