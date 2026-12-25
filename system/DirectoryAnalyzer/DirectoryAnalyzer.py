import argparse
import collections
import heapq
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Find the largest files and the space used by each file extension"


class DirectoryAnalyzer:
    @staticmethod
    def Analyze(Root, Top=10):
        Largest = []
        Extensions = collections.Counter()
        FileCount = 0
        TotalBytes = 0
        Skipped = []
        for Directory, Folders, Files in os.walk(Root, onerror=Skipped.append):
            for Name in Files:
                FilePath = os.path.join(Directory, Name)
                if os.path.islink(FilePath):
                    continue
                try:
                    Size = os.path.getsize(FilePath)
                except OSError as Error:
                    Skipped.append(Error)
                    continue
                FileCount += 1
                TotalBytes += Size
                Extensions[os.path.splitext(Name)[1].lower() or "NoExtension"] += Size
                heapq.heappush(Largest, (Size, FilePath))
                if len(Largest) > Top:
                    heapq.heappop(Largest)
        return {
            "Root": str(Root),
            "Files": FileCount,
            "TotalBytes": TotalBytes,
            "Skipped": len(Skipped),
            "LargestFiles": [
                {"Bytes": Size, "Path": FilePath}
                for Size, FilePath in sorted(Largest, reverse=True)
            ],
            "BytesByExtension": dict(Extensions.most_common(Top)),
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("Directory", nargs="?", default=".")
    Parser.add_argument("--Top", type=Application.BoundedInteger(1, 1000), default=10)
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    if not Path(Arguments.Directory).is_dir():
        raise ToolkitError(f"Not a directory: {Arguments.Directory}")
    Console.WriteRecord(
        DirectoryAnalyzer.Analyze(Arguments.Directory, Arguments.Top),
        Arguments.Structured,
    )


if __name__ == "__main__":
    Application.Run(Main)
