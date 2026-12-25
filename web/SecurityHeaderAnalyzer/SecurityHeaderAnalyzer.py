import argparse
import http.client
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Audit the HTTP security headers and cookie flags of a website"


class SecurityHeaderAnalyzer:
    @staticmethod
    def Fetch(Address, Timeout):
        if urllib.parse.urlsplit(Address).scheme not in ("http", "https"):
            raise ToolkitError("Address must start with http:// or https://")
        Request = urllib.request.Request(
            Address, headers={"User-Agent": "Arsenal-SecurityHeaderAnalyzer"}
        )
        try:
            with urllib.request.urlopen(Request, timeout=Timeout) as Response:
                return Response.status, Response.geturl(), Response.headers
        except urllib.error.HTTPError as Error:
            return Error.code, Error.geturl(), Error.headers
        except (urllib.error.URLError, http.client.HTTPException) as Error:
            raise ToolkitError(f"Request failed: {getattr(Error, 'reason', Error)}")

    @staticmethod
    def Evaluate(Address, Headers):
        Secure = Address.startswith("https://")
        Policy = (Headers.get("Content-Security-Policy") or "").lower()
        Transport = Headers.get("Strict-Transport-Security") or ""
        Checks = {
            "StrictTransportSecurity": Secure
            and bool(re.search(r'max-age\s*=\s*"?0*[1-9]', Transport, re.IGNORECASE)),
            "ContentSecurityPolicy": bool(Policy),
            "ContentTypeOptions": (Headers.get("X-Content-Type-Options") or "")
            .strip()
            .lower()
            == "nosniff",
            "FrameProtection": "frame-ancestors" in Policy
            or (Headers.get("X-Frame-Options") or "").strip().upper()
            in ("DENY", "SAMEORIGIN"),
            "ReferrerPolicy": bool(Headers.get("Referrer-Policy")),
            "PermissionsPolicy": bool(Headers.get("Permissions-Policy")),
        }
        Cookies = []
        for Line in Headers.get_all("Set-Cookie") or []:
            Segments = Line.split(";")
            Attributes = [Segment.strip().lower() for Segment in Segments[1:]]
            Cookies.append(
                {
                    "Name": Segments[0].split("=", 1)[0].strip(),
                    "Secure": "secure" in Attributes,
                    "HttpOnly": "httponly" in Attributes,
                    "SameSite": any(
                        Attribute.startswith("samesite=") for Attribute in Attributes
                    ),
                }
            )
        Disclosures = [
            f"{Name}: {Headers.get(Name)}"
            for Name in ("Server", "X-Powered-By", "X-AspNet-Version")
            if Headers.get(Name)
        ]
        return {
            "Score": f"{sum(Checks.values())}/{len(Checks)}",
            "Checks": {
                Name: "Pass" if Passed else "Missing" for Name, Passed in Checks.items()
            },
            "Cookies": Cookies,
            "Disclosures": Disclosures,
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Address", help="Target such as https://example.com")
    Parser.add_argument(
        "--Timeout", type=Application.BoundedInteger(1, 120), default=10
    )
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Status, FinalAddress, Headers = SecurityHeaderAnalyzer.Fetch(
        Arguments.Address, Arguments.Timeout
    )
    Result = {"Status": Status, "FinalAddress": FinalAddress}
    Result.update(SecurityHeaderAnalyzer.Evaluate(FinalAddress, Headers))
    Console.WriteRecord(Result, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
