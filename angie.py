#!/usr/bin/env python3

"""Repository-level utility for exploring Lightning Python Tools."""

import argparse
import configparser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.ini"
EXCLUDED_DIRECTORIES = {".git", ".venv", "__pycache__", "data", "logs"}


def discover_python_files():
    return sorted(
        path.relative_to(ROOT)
        for path in ROOT.rglob("*.py")
        if not any(part in EXCLUDED_DIRECTORIES for part in path.relative_to(ROOT).parts)
    )


def list_scripts():
    for path in discover_python_files():
        print(path)


def check_configuration():
    if not CONFIG_PATH.exists():
        print("config.ini is missing; copy config.ini.example to config.ini.")
        return 1

    config = configparser.ConfigParser()
    config.read(CONFIG_PATH)

    required_sections = ("credentials", "paths", "telegram", "system", "urls")
    missing_sections = [section for section in required_sections if not config.has_section(section)]

    if missing_sections:
        print("Missing config sections: " + ", ".join(missing_sections))
        return 1

    print("config.ini exists and all expected sections are present.")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Angie: explore and check the Lightning Python Tools repository."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="List repository Python scripts.")
    subparsers.add_parser("check", help="Check the local configuration.")
    args = parser.parse_args()

    if args.command == "list":
        list_scripts()
        return 0
    if args.command == "check":
        return check_configuration()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
