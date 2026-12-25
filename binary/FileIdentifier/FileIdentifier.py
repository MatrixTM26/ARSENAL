import argparse
import collections
import hashlib
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console

Description = "Identify file types by magic bytes and report hashes and entropy"


class FileIdentifier:
    Signatures = (
        (0, b"\x7fELF", "ExecutableLinkableFormat"),
        (0, b"MZ", "PortableExecutable"),
        (0, b"\xfe\xed\xfa\xce", "MachObject32"),
        (0, b"\xce\xfa\xed\xfe", "MachObject32"),
        (0, b"\xfe\xed\xfa\xcf", "MachObject64"),
        (0, b"\xcf\xfa\xed\xfe", "MachObject64"),
        (0, b"\xca\xfe\xba\xbe", "JavaClassOrUniversalMachObject"),
        (0, b"dex\n", "AndroidDalvikExecutable"),
        (0, b"\x00asm", "WebAssembly"),
        (0, b"#!", "Script"),
        (0, b"\x89PNG\r\n\x1a\n", "PortableNetworkGraphicsImage"),
        (0, b"\xff\xd8\xff", "JointPhotographicExpertsGroupImage"),
        (0, b"GIF87a", "GraphicsInterchangeFormatImage"),
        (0, b"GIF89a", "GraphicsInterchangeFormatImage"),
        (0, b"%PDF", "PortableDocumentFormat"),
        (0, b"PK\x03\x04", "ZipArchiveOrAndroidPackageOrOfficeDocument"),
        (0, b"\x1f\x8b", "GzipArchive"),
        (0, b"BZh", "Bzip2Archive"),
        (0, b"\xfd7zXZ\x00", "XzArchive"),
        (0, b"7z\xbc\xaf\x27\x1c", "SevenZipArchive"),
        (0, b"Rar!\x1a\x07", "RarArchive"),
        (257, b"ustar", "TarArchive"),
        (0, b"SQLite format 3\x00", "SqliteDatabase"),
        (0, b"ARSENAL1", "ArsenalEncryptedData"),
    )

    @classmethod
    def Type(Class, Head):
        for Offset, Magic, Label in Class.Signatures:
            if Head[Offset : Offset + len(Magic)] == Magic:
                return Label
        if not Head:
            return "Empty"
        if b"\x00" in Head:
            return "UnknownBinary"
        try:
            Head.decode("utf-8")
        except UnicodeDecodeError as Error:
            if Error.start < len(Head) - 3:
                return "UnknownBinary"
        return "Text"

    @staticmethod
    def Entropy(Counts, Size):
        if not Size:
            return 0.0
        return -sum(Count / Size * math.log2(Count / Size) for Count in Counts.values())

    @classmethod
    def Identify(Class, FilePath):
        Hashers = {
            "Md5": hashlib.md5(),
            "Sha1": hashlib.sha1(),
            "Sha256": hashlib.sha256(),
        }
        Counts = collections.Counter()
        Head = b""
        Size = 0
        with open(FilePath, "rb") as Stream:
            for Chunk in iter(lambda: Stream.read(1024 * 1024), b""):
                Head = Head or Chunk[:4096]
                Size += len(Chunk)
                Counts.update(Chunk)
                for Hasher in Hashers.values():
                    Hasher.update(Chunk)
        Entropy = Class.Entropy(Counts, Size)
        return {
            "File": str(FilePath),
            "Type": Class.Type(Head),
            "Size": Size,
            "Entropy": round(Entropy, 4),
            "LikelyCompressedOrEncrypted": Entropy > 7.2,
            "Hashes": {Name: Hasher.hexdigest() for Name, Hasher in Hashers.items()},
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Files", nargs="+")
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Results = [FileIdentifier.Identify(FilePath) for FilePath in Arguments.Files]
    if Arguments.Structured:
        Console.WriteRecord(Results, True)
        return
    for Result in Results:
        Console.WriteRecord(Result)
        print()


if __name__ == "__main__":
    Application.Run(Main)
