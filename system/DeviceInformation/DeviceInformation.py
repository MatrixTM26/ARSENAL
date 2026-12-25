import argparse
import ctypes
import json
import os
import platform
import re
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console

Description = (
    "Show operating system, processor, memory, storage, network, and battery statistics"
)


class DeviceInformation:
    System = platform.system()
    Termux = "com.termux" in os.environ.get("PREFIX", "")

    @staticmethod
    def Command(Arguments):
        try:
            Result = subprocess.run(
                Arguments, capture_output=True, text=True, errors="replace", timeout=5
            )
        except (OSError, subprocess.SubprocessError):
            return ""
        return Result.stdout.strip() if Result.returncode == 0 else ""

    @staticmethod
    def ReadFile(FilePath):
        try:
            return Path(FilePath).read_text(encoding="utf-8", errors="replace").strip()
        except OSError:
            return ""

    @staticmethod
    def Size(Bytes):
        Value = float(Bytes)
        for Unit in ("B", "KiB", "MiB", "GiB", "TiB"):
            if Value < 1024 or Unit == "TiB":
                return f"{Value:.1f} {Unit}"
            Value /= 1024

    @classmethod
    def ProcessorModel(Class):
        if Class.System == "Darwin":
            return (
                Class.Command(["sysctl", "-n", "machdep.cpu.brand_string"])
                or platform.processor()
            )
        for Line in Class.ReadFile("/proc/cpuinfo").splitlines():
            if Line.startswith(("model name", "Hardware")):
                return Line.split(":", 1)[1].strip()
        return platform.processor() or platform.machine()

    @classmethod
    def MemoryBytes(Class):
        if Class.System == "Windows":

            class MemoryStatus(ctypes.Structure):
                _fields_ = [("Length", ctypes.c_ulong), ("Load", ctypes.c_ulong)] + [
                    (Name, ctypes.c_ulonglong)
                    for Name in (
                        "TotalPhysical",
                        "AvailablePhysical",
                        "TotalPageFile",
                        "AvailablePageFile",
                        "TotalVirtual",
                        "AvailableVirtual",
                        "AvailableExtended",
                    )
                ]

            Status = MemoryStatus()
            Status.Length = ctypes.sizeof(MemoryStatus)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(Status))
            return Status.TotalPhysical, Status.AvailablePhysical
        if Class.System == "Darwin":
            Total = Class.Command(["sysctl", "-n", "hw.memsize"])
            Report = Class.Command(["vm_stat"])
            PageSize = re.search(r"page size of (\d+)", Report)
            Pages = sum(
                int(Value)
                for Value in re.findall(
                    r"Pages (?:free|inactive|speculative):\s+(\d+)", Report
                )
            )
            return int(Total or 0), Pages * int(PageSize.group(1) if PageSize else 4096)
        Values = dict(
            re.findall(
                r"^(\w+):\s+(\d+)", Class.ReadFile("/proc/meminfo"), re.MULTILINE
            )
        )
        return int(Values.get("MemTotal", 0)) * 1024, int(
            Values.get("MemAvailable", 0)
        ) * 1024

    @classmethod
    def Memory(Class):
        Total, Available = Class.MemoryBytes()
        if not Total:
            return None
        return {
            "Total": Class.Size(Total),
            "Available": Class.Size(Available),
            "UsedPercent": round((Total - Available) * 100 / Total, 1),
        }

    @classmethod
    def UptimeSeconds(Class):
        if Class.System == "Windows":
            ctypes.windll.kernel32.GetTickCount64.restype = ctypes.c_ulonglong
            return ctypes.windll.kernel32.GetTickCount64() / 1000
        if hasattr(time, "CLOCK_BOOTTIME"):
            return time.clock_gettime(time.CLOCK_BOOTTIME)
        Match = re.search(
            r"sec = (\d+)", Class.Command(["sysctl", "-n", "kern.boottime"])
        )
        return time.time() - int(Match.group(1)) if Match else None

    @classmethod
    def Uptime(Class):
        Seconds = Class.UptimeSeconds()
        if Seconds is None:
            return None
        Days, Remainder = divmod(int(Seconds), 86400)
        Hours, Remainder = divmod(Remainder, 3600)
        return f"{Days}d {Hours}h {Remainder // 60}m"

    @staticmethod
    def LocalAddress():
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as Connection:
                Connection.connect(("192.0.2.1", 80))
                return Connection.getsockname()[0]
        except OSError:
            return None

    @classmethod
    def Battery(Class):
        if Class.Termux and shutil.which("termux-battery-status"):
            Report = Class.Command(["termux-battery-status"])
            if Report:
                Values = json.loads(Report)
                return f"{Values.get('percentage')}% {Values.get('status')}"
        if Class.System == "Darwin":
            Match = re.search(
                r"(\d+)%; ([^;]+)", Class.Command(["pmset", "-g", "batt"])
            )
            return f"{Match.group(1)}% {Match.group(2)}" if Match else None
        if Class.System == "Windows":

            class PowerStatus(ctypes.Structure):
                _fields_ = [
                    ("Line", ctypes.c_byte),
                    ("Flag", ctypes.c_byte),
                    ("Percent", ctypes.c_ubyte),
                    ("Reserved", ctypes.c_byte),
                    ("LifeTime", ctypes.c_ulong),
                    ("FullLifeTime", ctypes.c_ulong),
                ]

            Status = PowerStatus()
            ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(Status))
            return f"{Status.Percent}%" if Status.Percent <= 100 else None
        for Directory in Path("/sys/class/power_supply").glob("*"):
            if Class.ReadFile(Directory / "type") == "Battery" and Class.ReadFile(
                Directory / "capacity"
            ):
                return f"{Class.ReadFile(Directory / 'capacity')}% {Class.ReadFile(Directory / 'status')}"
        return None

    @classmethod
    def Storage(Class):
        Location = str(Path.home())
        Usage = shutil.disk_usage(Location)
        return {
            "Path": Location,
            "Total": Class.Size(Usage.total),
            "Used": Class.Size(Usage.used),
            "Free": Class.Size(Usage.free),
        }

    @staticmethod
    def Safely(Probe):
        try:
            return Probe()
        except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
            return None

    @classmethod
    def Collect(Class):
        Load = getattr(os, "getloadavg", None)
        return {
            "System": {
                "OperatingSystem": "Android (Termux)" if Class.Termux else Class.System,
                "Release": platform.release(),
                "Architecture": platform.machine(),
                "Hostname": platform.node(),
                "Python": platform.python_version(),
                "Uptime": Class.Safely(Class.Uptime),
            },
            "Processor": {
                "Model": Class.Safely(Class.ProcessorModel),
                "LogicalCores": os.cpu_count(),
                "LoadAverage": Class.Safely(
                    lambda: ", ".join(f"{Value:.2f}" for Value in Load())
                )
                if Load
                else None,
            },
            "Memory": Class.Safely(Class.Memory),
            "Storage": Class.Safely(Class.Storage),
            "LocalAddress": Class.LocalAddress(),
            "Battery": Class.Safely(Class.Battery),
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Console.WriteRecord(DeviceInformation.Collect(), Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
