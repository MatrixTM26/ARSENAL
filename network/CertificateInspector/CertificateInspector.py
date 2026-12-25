import argparse
import hashlib
import socket
import ssl
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console

Description = "Inspect the TLS certificate, protocol, and cipher of a server"


class CertificateInspector:
    def __init__(Self, Host, Port=443, Timeout=10, AuthorityFile=None):
        Self.Host = Host
        Self.Port = Port
        Self.Timeout = Timeout
        Self.AuthorityFile = AuthorityFile

    def Handshake(Self, Context):
        with socket.create_connection(
            (Self.Host, Self.Port), timeout=Self.Timeout
        ) as Connection:
            with Context.wrap_socket(Connection, server_hostname=Self.Host) as Secured:
                return (
                    Secured.getpeercert(),
                    Secured.getpeercert(binary_form=True),
                    Secured.version(),
                    Secured.cipher()[0],
                )

    @staticmethod
    def Name(Entries):
        return ", ".join(f"{Key}={Value}" for Group in Entries for Key, Value in Group)

    def Inspect(Self):
        Context = ssl.create_default_context(cafile=Self.AuthorityFile)
        Failure = None
        try:
            Certificate, Binary, Protocol, Cipher = Self.Handshake(Context)
        except ssl.SSLCertVerificationError as Error:
            Failure = Error.verify_message
            Context.check_hostname = False
            Context.verify_mode = ssl.CERT_NONE
            Certificate, Binary, Protocol, Cipher = Self.Handshake(Context)
        Result = {
            "Host": Self.Host,
            "Port": Self.Port,
            "Trusted": Failure is None,
            "Protocol": Protocol,
            "Cipher": Cipher,
            "FingerprintSha256": hashlib.sha256(Binary).hexdigest(),
        }
        if Failure:
            Result["Reason"] = Failure
            return Result
        Expiry = ssl.cert_time_to_seconds(Certificate["notAfter"])
        Result.update(
            {
                "Subject": Self.Name(Certificate.get("subject", ())),
                "Issuer": Self.Name(Certificate.get("issuer", ())),
                "ValidFrom": Certificate["notBefore"],
                "ValidUntil": Certificate["notAfter"],
                "DaysRemaining": int((Expiry - time.time()) // 86400),
                "SerialNumber": Certificate.get("serialNumber"),
                "AlternativeNames": [
                    Value for Kind, Value in Certificate.get("subjectAltName", ())
                ],
            }
        )
        return Result


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Host")
    Parser.add_argument(
        "--Port", type=Application.BoundedInteger(1, 65535), default=443
    )
    Parser.add_argument(
        "--Timeout", type=Application.BoundedInteger(1, 120), default=10
    )
    Parser.add_argument("--AuthorityFile", help="Custom certificate authority bundle")
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Inspector = CertificateInspector(
        Arguments.Host, Arguments.Port, Arguments.Timeout, Arguments.AuthorityFile
    )
    Result = Inspector.Inspect()
    Console.WriteRecord(Result, Arguments.Structured)
    return 0 if Result["Trusted"] else 1


if __name__ == "__main__":
    Application.Run(Main)
