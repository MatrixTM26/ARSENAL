import argparse
import struct
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.Toolkit import Application, InputSource, OutputTarget, ToolkitError

Description = "Generate QR codes in the terminal or as PNG and SVG images"


class QuickResponseGenerator:
    Corrections = {"Low": "L", "Medium": "M", "Quartile": "Q", "High": "H"}

    @classmethod
    def Matrix(Class, Data, Correction="Medium", Border=4):
        try:
            import qrcode
        except ImportError:
            raise ToolkitError("Missing dependency, run: pip install qrcode")
        Level = getattr(
            qrcode.constants, f"ERROR_CORRECT_{Class.Corrections[Correction]}"
        )
        Code = qrcode.QRCode(error_correction=Level, border=Border)
        Code.add_data(Data)
        try:
            Code.make(fit=True)
        except (qrcode.exceptions.DataOverflowError, ValueError):
            raise ToolkitError("Input is too large for a QR code")
        return Code.get_matrix()

    @staticmethod
    def Terminal(Matrix, Invert=False):
        Rows = [[Dark == Invert for Dark in Row] for Row in Matrix]
        if len(Rows) % 2:
            Rows.append([not Invert] * len(Rows[0]))
        Blocks = {
            (True, True): "\u2588",
            (True, False): "\u2580",
            (False, True): "\u2584",
            (False, False): " ",
        }
        return "\n".join(
            "".join(Blocks[Pair] for Pair in zip(Rows[Index], Rows[Index + 1]))
            for Index in range(0, len(Rows), 2)
        )

    @staticmethod
    def PortableNetworkGraphics(Matrix, Scale=10):
        def Chunk(Kind, Body):
            return (
                struct.pack(">I", len(Body))
                + Kind
                + Body
                + struct.pack(">I", zlib.crc32(Kind + Body))
            )

        Width = len(Matrix) * Scale
        Lines = []
        for Row in Matrix:
            Pixels = b"".join((b"\x00" if Dark else b"\xff") * Scale for Dark in Row)
            Lines.append((b"\x00" + Pixels) * Scale)
        Header = struct.pack(">IIBBBBB", Width, Width, 8, 0, 0, 0, 0)
        return (
            b"\x89PNG\r\n\x1a\n"
            + Chunk(b"IHDR", Header)
            + Chunk(b"IDAT", zlib.compress(b"".join(Lines), 9))
            + Chunk(b"IEND", b"")
        )

    @staticmethod
    def ScalableVectorGraphics(Matrix, Scale=10):
        Size = len(Matrix)
        Drawing = "".join(
            f"M{Column} {Row}h1v1h-1z"
            for Row, Values in enumerate(Matrix)
            for Column, Dark in enumerate(Values)
            if Dark
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{Size * Scale}" height="{Size * Scale}" '
            f'viewBox="0 0 {Size} {Size}" shape-rendering="crispEdges">'
            f'<rect width="{Size}" height="{Size}" fill="#fff"/><path d="{Drawing}" fill="#000"/></svg>\n'
        ).encode("utf-8")


def Main():
    Parser = argparse.ArgumentParser(description=Description)
    Parser.add_argument(
        "--Correction",
        choices=list(QuickResponseGenerator.Corrections),
        default="Medium",
    )
    Parser.add_argument("--Border", type=Application.BoundedInteger(0, 20), default=4)
    Parser.add_argument("--Scale", type=Application.BoundedInteger(1, 50), default=10)
    Parser.add_argument(
        "--Invert", action="store_true", help="Use on terminals with a light background"
    )
    InputSource.AddArguments(Parser)
    OutputTarget.AddArguments(Parser)
    Arguments = Parser.parse_args()
    Data = InputSource.ReadText(Arguments)
    if not Data:
        raise ToolkitError("Input must not be empty")
    Matrix = QuickResponseGenerator.Matrix(Data, Arguments.Correction, Arguments.Border)
    if not Arguments.Output:
        print(QuickResponseGenerator.Terminal(Matrix, Arguments.Invert))
        return
    Renderers = {
        ".png": QuickResponseGenerator.PortableNetworkGraphics,
        ".svg": QuickResponseGenerator.ScalableVectorGraphics,
    }
    Renderer = Renderers.get(Path(Arguments.Output).suffix.lower())
    if Renderer is None:
        raise ToolkitError("Output file must end with .png or .svg")
    OutputTarget.WriteBytes(
        Renderer(Matrix, Arguments.Scale), Arguments.Output, Arguments.Force
    )


if __name__ == "__main__":
    Application.Run(Main)
