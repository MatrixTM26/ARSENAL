import argparse
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, Console, ToolkitError

Description = "Parse ELF, PE, and Mach-O headers and report binary hardening features"


class ExecutableHeaderParser:
    LinkableMachines = {
        0x03: "x86",
        0x08: "MIPS",
        0x14: "PowerPC",
        0x15: "PowerPC64",
        0x28: "ARM",
        0x3E: "x86-64",
        0xB7: "AArch64",
        0xF3: "RISC-V",
    }
    PortableMachines = {
        0x14C: "x86",
        0x8664: "x86-64",
        0x1C0: "ARM",
        0x1C4: "ARMv7",
        0xAA64: "AArch64",
    }
    ObjectMachines = {7: "x86", 0x01000007: "x86-64", 12: "ARM", 0x0100000C: "AArch64"}
    Subsystems = {
        1: "Native",
        2: "WindowsGraphical",
        3: "WindowsConsole",
        10: "FirmwareApplication",
    }

    def __init__(Self, Data):
        Self.Data = Data

    def Read(Self, Format, Offset):
        return struct.unpack_from(Format, Self.Data, Offset)

    def Parse(Self):
        try:
            if Self.Data.startswith(b"\x7fELF"):
                return Self.ParseLinkable()
            if Self.Data.startswith(b"MZ"):
                return Self.ParsePortable()
            if Self.Data[:4] in (
                b"\xfe\xed\xfa\xce",
                b"\xce\xfa\xed\xfe",
                b"\xfe\xed\xfa\xcf",
                b"\xcf\xfa\xed\xfe",
            ):
                return Self.ParseMachObject()
            if Self.Data[:4] == b"\xca\xfe\xba\xbe":
                return Self.ParseUniversal()
        except (struct.error, IndexError):
            raise ToolkitError("Truncated or malformed executable header")
        raise ToolkitError("Not an ELF, PE, or Mach-O file")

    def ParseLinkable(Self):
        Wide = Self.Data[4] == 2
        Order = "<" if Self.Data[5] == 1 else ">"
        Layout = Order + ("HHIQQQIHHHHHH" if Wide else "HHIIIIIHHHHHH")
        (
            Kind,
            Machine,
            Version,
            Entry,
            ProgramOffset,
            SectionOffset,
            Flags,
            HeaderSize,
            ProgramSize,
            ProgramCount,
            SectionSize,
            SectionCount,
            NameIndex,
        ) = Self.Read(Layout, 16)
        Segments = []
        for Index in range(ProgramCount):
            Position = ProgramOffset + Index * ProgramSize
            if Wide:
                Type, Permission, Offset, Virtual, Physical, FileSize = Self.Read(
                    Order + "IIQQQQ", Position
                )
            else:
                Type, Offset, Virtual, Physical, FileSize, MemorySize, Permission = (
                    Self.Read(Order + "IIIIIII", Position)
                )
            Segments.append((Type, Permission, Offset, FileSize))
        Dynamic = {}
        EntryFormat = Order + ("qQ" if Wide else "iI")
        EntryLength = struct.calcsize(EntryFormat)
        for Type, Permission, Offset, FileSize in Segments:
            if Type != 2:
                continue
            for Position in range(
                Offset, Offset + FileSize - EntryLength + 1, EntryLength
            ):
                Tag, Value = Self.Read(EntryFormat, Position)
                if Tag == 0:
                    break
                Dynamic[Tag] = Value
        Types = {Segment[0] for Segment in Segments}
        BindNow = (
            24 in Dynamic
            or bool(Dynamic.get(30, 0) & 0x8)
            or bool(Dynamic.get(0x6FFFFFFB, 0) & 0x1)
        )
        Independent = Kind == 3 and (
            3 in Types or bool(Dynamic.get(0x6FFFFFFB, 0) & 0x08000000)
        )
        Stack = [Segment[1] for Segment in Segments if Segment[0] == 0x6474E551]
        Relocation = "None"
        if 0x6474E552 in Types:
            Relocation = "Full" if BindNow else "Partial"
        SymbolTable = any(
            Self.Read(Order + "I", SectionOffset + Index * SectionSize + 4)[0] == 2
            for Index in range(SectionCount)
        )
        Names = {1: "Relocatable", 2: "Executable", 3: "SharedObject", 4: "CoreDump"}
        return {
            "Format": "ELF64" if Wide else "ELF32",
            "ByteOrder": "LittleEndian" if Order == "<" else "BigEndian",
            "Type": "PositionIndependentExecutable"
            if Independent
            else Names.get(Kind, hex(Kind)),
            "Architecture": Self.LinkableMachines.get(Machine, hex(Machine)),
            "EntryPoint": hex(Entry),
            "Segments": ProgramCount,
            "Sections": SectionCount,
            "Stripped": not SymbolTable,
            "Hardening": {
                "PositionIndependent": Independent,
                "NonExecutableStack": bool(Stack) and not Stack[0] & 0x1,
                "RelocationReadOnly": Relocation,
                "StackCanary": b"__stack_chk_fail" in Self.Data,
            },
        }

    def ParsePortable(Self):
        Start = Self.Read("<I", 0x3C)[0]
        if Self.Data[Start : Start + 4] != b"PE\0\0":
            raise ToolkitError("MZ file without a PE signature")
        (
            Machine,
            SectionCount,
            Timestamp,
            SymbolOffset,
            SymbolCount,
            OptionalSize,
            Characteristics,
        ) = Self.Read("<HHIIIHH", Start + 4)
        Optional = Start + 24
        Magic = Self.Read("<H", Optional)[0]
        EntryPoint = Self.Read("<I", Optional + 16)[0]
        Subsystem, Protections = Self.Read("<HH", Optional + 68)
        Sections = []
        for Index in range(SectionCount):
            Position = Optional + OptionalSize + Index * 40
            Name, VirtualSize, VirtualAddress, RawSize = Self.Read("<8sIII", Position)
            Permission = Self.Read("<I", Position + 36)[0]
            Sections.append(
                {
                    "Name": Name.rstrip(b"\0").decode("utf-8", "replace"),
                    "VirtualSize": VirtualSize,
                    "RawSize": RawSize,
                    "WritableAndExecutable": bool(
                        Permission & 0x20000000 and Permission & 0x80000000
                    ),
                }
            )
        return {
            "Format": "PE32+" if Magic == 0x20B else "PE32",
            "Type": "DynamicLinkLibrary" if Characteristics & 0x2000 else "Executable",
            "Architecture": Self.PortableMachines.get(Machine, hex(Machine)),
            "Subsystem": Self.Subsystems.get(Subsystem, Subsystem),
            "EntryPoint": hex(EntryPoint),
            "CompileTimestamp": Timestamp,
            "Hardening": {
                "AddressSpaceLayoutRandomization": bool(Protections & 0x40),
                "HighEntropyAddresses": bool(Protections & 0x20),
                "DataExecutionPrevention": bool(Protections & 0x100),
                "ControlFlowGuard": bool(Protections & 0x4000),
            },
            "Sections": Sections,
        }

    def ParseMachObject(Self):
        Order = "<" if Self.Data[:1] in (b"\xce", b"\xcf") else ">"
        Magic, Machine, Variant, Kind, CommandCount, CommandSize, Flags = Self.Read(
            Order + "IIIIIII", 0
        )
        Names = {1: "Relocatable", 2: "Executable", 6: "DynamicLibrary", 8: "Bundle"}
        return {
            "Format": "MachObject64" if Magic == 0xFEEDFACF else "MachObject32",
            "Type": Names.get(Kind, Kind),
            "Architecture": Self.ObjectMachines.get(Machine, hex(Machine)),
            "LoadCommands": CommandCount,
            "Hardening": {
                "PositionIndependent": bool(Flags & 0x200000),
                "NonExecutableStack": not Flags & 0x20000,
            },
        }

    def ParseUniversal(Self):
        Count = Self.Read(">I", 4)[0]
        if not 0 < Count < 30:
            raise ToolkitError(
                "This is a Java class file, not a universal Mach-O binary"
            )
        Machines = [Self.Read(">I", 8 + Index * 20)[0] for Index in range(Count)]
        return {
            "Format": "UniversalMachObject",
            "Architectures": [
                Self.ObjectMachines.get(Machine, hex(Machine)) for Machine in Machines
            ],
        }


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument("File")
    Parser.add_argument("--Structured", action="store_true", help="Print JSON output")
    Arguments = Parser.parse_args()
    Result = ExecutableHeaderParser(Path(Arguments.File).read_bytes()).Parse()
    Console.WriteRecord(Result, Arguments.Structured)


if __name__ == "__main__":
    Application.Run(Main)
