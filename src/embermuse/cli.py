"""Command line surface for EmberMuse."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable

from .storage import append_entry


@dataclass
class EntryHint:
    tag: str
    description: str


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="embermuse",
        description="CLI for capturing fleeting creative sparks.",
    )

    subparsers = parser.add_subparsers(dest="command")

    log_parser = subparsers.add_parser("log", help="Record a quick idea with context.")
    log_parser.add_argument("note", help="Short sentence about what sparked you.")
    log_parser.add_argument("--tags", "-t", nargs="+", default=[], help="Tags to keep the note searchable.")
    log_parser.add_argument("--energy", "-e", type=int, choices=range(1, 6), default=3, help="Energy level (1-5).")

    subparsers.add_parser("plan", help="Summarize recent entries into a weekly lane.")
    subparsers.add_parser("status", help="Show the freshest sparks and their moods.")

    return parser


def handle_log(args: argparse.Namespace) -> None:
    energy = args.energy
    tags = args.tags or []
    entry = append_entry(args.note, tags, energy)
    print("Captured spark:", entry["note"])
    print("Energy:", entry["energy"], "/ 5")
    if entry["tags"]:
        print("Tags:", ", ".join(entry["tags"]))
    print("Logged at", entry["logged_at"])


def handle_plan() -> None:
    print("Pulling together a weekly lane...")
    hints: Iterable[EntryHint] = [
        EntryHint("mood", "Capture how the idea felt."),
        EntryHint("medium", "Decide if it is writing, sketches, or code."),
    ]
    for hint in hints:
        print(f"- {hint.tag}: {hint.description}")


def handle_status() -> None:
    print("EmberMuse status: keeping recent sparks warm.")


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    parsed = parser.parse_args(argv)
    if parsed.command == "log":
        handle_log(parsed)
    elif parsed.command == "plan":
        handle_plan()
    elif parsed.command == "status":
        handle_status()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
