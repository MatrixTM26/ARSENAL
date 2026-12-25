import ast
import subprocess
import sys
from pathlib import Path


class Arsenal:
    Root = Path(__file__).resolve().parent
    Categories = ("web", "network", "binary", "debug", "crypto", "system", "developer")

    @classmethod
    def Discover(Class):
        Tools = {}
        for Category in Class.Categories:
            for Directory in sorted((Class.Root / Category).glob("*")):
                Script = Directory / f"{Directory.name}.py"
                if Script.is_file():
                    Tools[Directory.name] = (Category, Script)
        return Tools

    @staticmethod
    def Describe(Script):
        for Node in ast.parse(Script.read_text(encoding="utf-8")).body:
            if (
                isinstance(Node, ast.Assign)
                and getattr(Node.targets[0], "id", None) == "Description"
            ):
                return ast.literal_eval(Node.value)
        return ""

    @classmethod
    def ShowList(Class):
        Current = None
        for Name, (Category, Script) in Class.Discover().items():
            if Category != Current:
                Current = Category
                print(f"\n[{Category}]")
            print(f"  {Name.ljust(44)}{Class.Describe(Script)}")
        print("\nUsage: python Arsenal.py <ToolName> [arguments]")
        return 0

    @classmethod
    def Main(Class, Arguments):
        if not Arguments or Arguments[0].lower() in ("list", "-h", "--help"):
            return Class.ShowList()
        Matches = {
            Name.lower(): Script
            for Name, (Category, Script) in Class.Discover().items()
        }
        Script = Matches.get(Arguments[0].lower())
        if Script is None:
            print(
                f"Error: unknown tool {Arguments[0]!r}, run: python Arsenal.py List",
                file=sys.stderr,
            )
            return 1
        try:
            return subprocess.call([sys.executable, str(Script), *Arguments[1:]])
        except KeyboardInterrupt:
            return 130


if __name__ == "__main__":
    sys.exit(Arsenal.Main(sys.argv[1:]))
