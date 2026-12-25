import argparse
import http.client
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Inspect robots.txt, security.txt, and sitemap.xml of a website"


class WellKnownFileInspector:
    Locations = {
        "Robots": "/robots.txt",
        "SecurityContact": "/.well-known/security.txt",
        "Sitemap": "/sitemap.xml",
    }

    @staticmethod
    def Fetch(Address, Timeout):
        Request = urllib.request.Request(
            Address, headers={"User-Agent": "Arsenal-WellKnownFileInspector"}
        )
        try:
            with urllib.request.urlopen(Request, timeout=Timeout) as Response:
                return Response.status, Response.read(512 * 1024)
        except urllib.error.HTTPError as Error:
            return Error.code, b""
        except (urllib.error.URLError, http.client.HTTPException) as Error:
            raise ToolkitError(f"Request failed: {getattr(Error, 'reason', Error)}")

    @classmethod
    def Inspect(Class, Address, Timeout):
        Parts = urllib.parse.urlsplit(Address)
        if Parts.scheme not in ("http", "https") or not Parts.netloc:
            raise ToolkitError("Address must look like https://example.com")
        Base = f"{Parts.scheme}://{Parts.netloc}"
        Result = {}
        for Name, Location in Class.Locations.items():
            Status, Body = Class.Fetch(Base + Location, Timeout)
            Entry = {"Address": Base + Location, "Status": Status, "Size": len(Body)}
            Lines = Body.decode("utf-8", "replace").splitlines()
            if Name == "Robots" and Status == 200:
                Entry["Disallowed"] = sorted(
                    {
                        Line.split(":", 1)[1].split("#")[0].strip()
                        for Line in Lines
                        if Line.lower().startswith("disallow:")
                        and Line.split(":", 1)[1].split("#")[0].strip()
                    }
                )
            if Name == "SecurityContact" and Status == 200:
                Entry["Contacts"] = [
                    Line.split(":", 1)[1].strip()
                    for Line in Lines
                    if Line.lower().startswith("contact:")
                ]
            Result[Name] = Entry
        return Result


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Address", help="Website such as https://example.com")
    Parser.add_argument(
        "--Timeout", type=Application.BoundedInteger(1, 120), default=10
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Console.WriteRecord(
        WellKnownFileInspector.Inspect(Arguments.Address, Arguments.Timeout),
        Arguments.Structured,
    )


if __name__ == "__main__":
    Application.Run(Main)
