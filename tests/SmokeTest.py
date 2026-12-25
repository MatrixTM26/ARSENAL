import http.server
import os
import subprocess
import sys
import tempfile
import threading
from pathlib import Path


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(Self, Format, *Arguments):
        pass


class SmokeTest:
    Root = Path(__file__).resolve().parents[1]

    def __init__(Self, Directory):
        Self.Directory = Path(Directory)
        Self.Failures = []
        Self.Skipped = []

    def Run(Self, *Arguments):
        Environment = dict(
            os.environ, ArsenalPassword="SmokeTestPassword", PYTHONDONTWRITEBYTECODE="1"
        )
        return subprocess.run(
            [sys.executable, str(Self.Root / "Arsenal.py"), *Arguments],
            capture_output=True,
            env=Environment,
            cwd=Self.Directory,
            timeout=120,
        )

    def Check(Self, Label, Expected, *Arguments):
        Result = Self.Run(*Arguments)
        Output = (Result.stdout + Result.stderr).decode("utf-8", "replace")
        if "Missing dependency" in Output:
            Self.Skipped.append(Label)
            print(f"SKIP  {Label}")
        elif Result.returncode != 0 or Expected not in Output:
            Self.Failures.append(Label)
            print(f"FAIL  {Label}\n{Output}")
        else:
            print(f"PASS  {Label}")

    def Execute(Self):
        Sample = Self.Directory / "sample.log"
        Sample.write_text(
            "2026-01-01 ERROR Failed password for root from 10.0.0.5\n"
            '10.0.0.9 - - "GET /index.html HTTP/1.1" 404 12\n',
            encoding="utf-8",
        )
        Self.Check(
            "BaseEncoder Encode",
            "QXJzZW5hbA==",
            "BaseEncoder",
            "Encode",
            "--Text",
            "Arsenal",
        )
        Self.Check(
            "BaseEncoder Decode",
            "Arsenal",
            "BaseEncoder",
            "Decode",
            "--Text",
            "QXJzZW5hbA",
        )
        Self.Check(
            "HashGenerator",
            "ba7816bf8f01cfea",
            "HashGenerator",
            "Generate",
            "--Text",
            "abc",
        )
        Self.Check("SecretGenerator", "EntropyBits", "SecretGenerator", "Password")
        Self.Check(
            "DataEncryptor Encrypt",
            "Saved",
            "DataEncryptor",
            "Encrypt",
            "--File",
            "sample.log",
            "--PasswordVariable",
            "ArsenalPassword",
            "--Output",
            "sample.encrypted",
        )
        Self.Check(
            "DataEncryptor Decrypt",
            "Failed password",
            "DataEncryptor",
            "Decrypt",
            "--File",
            "sample.encrypted",
            "--PasswordVariable",
            "ArsenalPassword",
        )
        Self.Check(
            "UniformResourceLocatorEncoder",
            "a%20b%26c",
            "UniformResourceLocatorEncoder",
            "Encode",
            "--Text",
            "a b&c",
        )
        Token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhcnNlbmFsIiwiZXhwIjoxfQ.c2lnbmF0dXJl"
        Self.Check(
            "TokenInspector",
            "Token has expired",
            "JavaScriptObjectNotationWebTokenInspector",
            "--Text",
            Token,
        )
        Server = http.server.ThreadingHTTPServer(
            ("127.0.0.1", 0),
            lambda *Parameters: QuietHandler(
                *Parameters, directory=str(Self.Directory)
            ),
        )
        Port = Server.server_address[1]
        threading.Thread(target=Server.serve_forever, daemon=True).start()
        try:
            (Self.Directory / "robots.txt").write_text(
                "User-agent: *\nDisallow: /private\n", encoding="utf-8"
            )
            Address = f"http://127.0.0.1:{Port}"
            Self.Check(
                "SecurityHeaderAnalyzer", "Score", "SecurityHeaderAnalyzer", Address
            )
            Self.Check(
                "WellKnownFileInspector", "/private", "WellKnownFileInspector", Address
            )
            Self.Check(
                "PortScanner",
                f"Port={Port}",
                "PortScanner",
                "127.0.0.1",
                "--Ports",
                str(Port),
            )
        finally:
            Server.shutdown()
            Server.server_close()
        Self.Check(
            "DomainNameResolver",
            "127.0.0.1",
            "DomainNameResolver",
            "Lookup",
            "localhost",
        )
        Self.Check(
            "SubnetCalculator", "192.168.1.254", "SubnetCalculator", "192.168.1.10/24"
        )
        Self.Check("HexDumper", "|Arsenal|", "HexDumper", "Dump", "--Text", "Arsenal")
        Self.Check(
            "StringExtractor",
            "10.0.0.5",
            "StringExtractor",
            "--File",
            "sample.log",
            "--Match",
            "InternetProtocolAddress",
        )
        Self.Check("FileIdentifier", "Text", "FileIdentifier", "sample.log")
        Self.Check(
            "ExecutableHeaderParser",
            "Format",
            "ExecutableHeaderParser",
            os.path.realpath(sys.executable),
        )
        Self.Check("LogAnalyzer", "10.0.0.5", "LogAnalyzer", "--File", "sample.log")
        Self.Check("DeviceInformation", "OperatingSystem", "DeviceInformation")
        Self.Check("DirectoryAnalyzer", "LargestFiles", "DirectoryAnalyzer", ".")
        Self.Check(
            "QuickResponseGenerator Terminal",
            "\u2588",
            "QuickResponseGenerator",
            "--Text",
            "https://github.com/MatrixTM26",
        )
        Self.Check(
            "QuickResponseGenerator Image",
            "Saved",
            "QuickResponseGenerator",
            "--Text",
            "Arsenal",
            "--Output",
            "code.png",
        )
        Self.Check(
            "JsonFormatter",
            '{"a":1}',
            "JavaScriptObjectNotationFormatter",
            "Minify",
            "--Text",
            '{ "a": 1 }',
        )
        Self.Check(
            "TimestampConverter",
            "1970-01-01T00:00:00",
            "TimestampConverter",
            "FromUnix",
            "0",
        )
        print(f"\nFailed: {len(Self.Failures)}  Skipped: {len(Self.Skipped)}")
        return 1 if Self.Failures else 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as Temporary:
        sys.exit(SmokeTest(Temporary).Execute())
