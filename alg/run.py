import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--no-cache", action="store_true")
    args = parser.parse_args()

    output_dir = args.source.parent / "build" / args.source.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    binary = output_dir / f"{args.source.stem}.bin"
    ast = output_dir / f"{args.source.stem}.ast"

    translation = subprocess.run(
        [
            sys.executable,
            "-m",
            "alg.compiler.translator",
            str(args.source),
            str(binary),
            str(ast),
        ],
        check=False,
    )
    if translation.returncode:
        return translation.returncode

    command = [
        sys.executable,
        "-m",
        "alg.simulator.machine",
        str(binary),
    ]
    flags = ["--no-cache"] if args.no_cache else []

    input_path = args.input
    if input_path is None:
        default_input = args.source.with_name("input.txt")
        if default_input.is_file():
            input_path = default_input

    if input_path is not None:
        return subprocess.run([*command, str(input_path), *flags], check=False).returncode

    with TemporaryDirectory() as temp_dir:
        empty_input = Path(temp_dir) / "input.txt"
        empty_input.touch()
        return subprocess.run([*command, str(empty_input), *flags], check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
