import argparse
import json
from pathlib import Path
from . import inventory, mask_report, read_map, register, requirements


def main():
    parser = argparse.ArgumentParser(description="仅输出结构或数值 JSON")
    commands = parser.add_subparsers(dest="command", required=True)
    m = commands.add_parser("map")
    m.add_argument("csv")
    m.add_argument("delivery")
    m.add_argument("package")
    m.add_argument("frame", type=int)
    for name in ("fit", "mask"):
        commands.add_parser(name).add_argument("input", type=Path)
    args = parser.parse_args()
    if args.command == "map":
        rows = read_map(args.csv)
        result = inventory(rows, requirements(args.delivery, args.package), args.frame)
        result["rows"] = rows
    else:
        func = register if args.command == "fit" else mask_report
        result = func(**json.loads(args.input.read_text(encoding="utf-8-sig")))
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2))


if __name__ == "__main__":
    main()
