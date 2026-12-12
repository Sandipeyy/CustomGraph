#!/usr/bin/env python3
"""Create pixel-art contribution graphs using dated Git commits.

Preview:
    python customgraph.py --year 2025 --text "SANDIP"

Build a separate local repository:
    python customgraph.py --year 2025 --text "SANDIP" --commits 10 --build

Push to an EMPTY GitHub repository:
    python customgraph.py --year 2025 --text "SANDIP" --build --remote URL --push
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable

WEEKS = 53
DAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
LIT = "#"
EMPTY = "."

# Seven-row bitmap font. A blank column separates adjacent characters.
FONT: dict[str, tuple[str, ...]] = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "#....", "####.", "....#", "....#", "####."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".", ".", ".", ".", ".", ".", "."),
    ".": (".", ".", ".", ".", ".", ".", "#"),
    ",": ("..", "..", "..", "..", "..", ".#", "#."),
    "!": ("#", "#", "#", "#", "#", ".", "#"),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "-": ("...", "...", "...", "###", "...", "...", "..."),
    "_": ("....", "....", "....", "....", "....", "....", "####"),
    "+": (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    ":": (".", ".", "#", ".", "#", ".", "."),
    "/": ("...#.", "...#.", "..#..", ".#...", ".#...", "#....", "#...."),
    "(": ("..", ".#", "#.", "#.", "#.", ".#", ".."),
    ")": ("..", "#.", ".#", ".#", ".#", "#.", ".."),
    "'": ("#", "#", ".", ".", ".", ".", "."),
    '"': ("#.#", "#.#", "...", "...", "...", "...", "..."),
    "=": ("....", "....", "####", "....", "####", "....", "...."),
    "*": (".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."),
    "#": (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    "@": (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
}

for _character, _glyph in FONT.items():
    if len(_glyph) != 7 or len({len(row) for row in _glyph}) != 1:
        raise RuntimeError(f"Invalid seven-row glyph: {_character!r}")


def render_text(text: str) -> list[str]:
    """Convert text to seven rows of # and . pixels."""
    if not text:
        raise ValueError("Text cannot be empty.")
    normalized = text.upper()
    unsupported = sorted(set(normalized) - FONT.keys())
    if unsupported:
        chars = ", ".join(repr(char) for char in unsupported)
        raise ValueError(f"Unsupported character(s): {chars}")

    rows = ["" for _ in range(7)]
    for index, character in enumerate(normalized):
        glyph = FONT[character]
        gap = "." if index else ""
        for row_index in range(7):
            rows[row_index] += gap + glyph[row_index]
    return rows


def contribution_dates(text: str, year: int) -> tuple[list[str], list[dt.date]]:
    """Map lit pixels to dates in the selected calendar year."""
    if not 1970 <= year <= 9998:
        raise ValueError("Year must be between 1970 and 9998.")
    rows = render_text(text)
    width = len(rows[0])
    if width > WEEKS - 2:
        raise ValueError(
            f"Text is {width} columns wide; the maximum is {WEEKS - 2}. "
            "Use shorter text."
        )

    january_first = dt.date(year, 1, 1)
    grid_start = january_first - dt.timedelta(
        days=(january_first.weekday() + 1) % 7
    )
    left_padding = (WEEKS - width) // 2
    dates: list[dt.date] = []
    for column in range(width):
        for weekday in range(7):
            if rows[weekday][column] != LIT:
                continue
            day = grid_start + dt.timedelta(
                weeks=left_padding + column, days=weekday
            )
            if day.year == year:
                dates.append(day)
    if not dates:
        raise ValueError("The selected text produced no visible pixels.")
    return rows, sorted(dates)


def print_preview(rows: list[str], dates: list[dt.date], text: str, year: int) -> None:
    print(f"\nCustomGraph · {text!r} · {year}")
    print(f"{len(dates)} active pixel-days · {dates[0]} through {dates[-1]}\n")
    for label, row in zip(DAYS, rows):
        print(f"{label} {row.replace(LIT, '█').replace(EMPTY, '·')}")
    future = sum(day > dt.date.today() for day in dates)
    if future:
        print(f"\nNote: {future} pixel-days are in the future and will appear later.")


def git_config(key: str) -> str:
    result = subprocess.run(
        ["git", "config", "--get", key],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


def validate_identity(name: str, email: str) -> None:
    # Fast-import identity fields are line-oriented; reject protocol delimiters.
    if not name or any(ord(char) < 32 or char in "<>\r\n" for char in name):
        raise ValueError("Git user.name is missing or contains unsafe characters.")
    if not email or not re.fullmatch(r"[^@\s<>]+@[^@\s<>]+", email):
        raise ValueError("Set a valid Git user.email before building.")
    if any(ord(char) < 32 for char in email):
        raise ValueError("Git user.email contains invalid control characters.")


def fast_import_stream(
    dates: Iterable[dt.date], commits_per_day: int, name: str, email: str
) -> tuple[bytes, int]:
    """Build a fast-import stream with validated author fields."""
    chunks: list[bytes] = []
    sequence = 0
    for day in dates:
        for copy in range(commits_per_day):
            sequence += 1
            timestamp = int(dt.datetime(
                day.year, day.month, day.day, 12, copy,
                tzinfo=dt.timezone.utc,
            ).timestamp())
            message = f"CustomGraph pixel {day.isoformat()} ({copy + 1})\n".encode()
            content = f"pixel {sequence}\n".encode()
            chunks.extend((
                b"commit refs/heads/main\n",
                f"author {name} <{email}> {timestamp} +0000\n".encode("utf-8"),
                f"committer {name} <{email}> {timestamp} +0000\n".encode("utf-8"),
                f"data {len(message)}\n".encode(), message,
                b"M 100644 inline pixel.txt\n",
                f"data {len(content)}\n".encode(), content, b"\n",
            ))
    return b"".join(chunks), sequence


def build_repository(
    dates: list[dt.date], commits_per_day: int, output: Path,
    name: str, email: str, remote: str | None = None, push: bool = False,
) -> int:
    if output.exists():
        raise FileExistsError(
            f"{output} already exists. Choose another path with --out."
        )
    if push and not remote:
        raise ValueError("--push requires --remote with an EMPTY GitHub repository URL.")

    stream, total = fast_import_stream(dates, commits_per_day, name, email)
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", "-b", "main", str(output)], check=True)
    subprocess.run(
        ["git", "-C", str(output), "fast-import", "--quiet"],
        input=stream, check=True,
    )
    subprocess.run(["git", "-C", str(output), "checkout", "-q", "main"], check=True)

    if remote:
        subprocess.run(
            ["git", "-C", str(output), "remote", "add", "origin", remote],
            check=True,
        )
    if push:
        subprocess.run(
            ["git", "-C", str(output), "push", "-u", "origin", "main"],
            check=True,
        )
    return total


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Draw text on a GitHub contribution graph with dated Git commits.",
        epilog="Preview first. --build creates a NEW local repository. "
               "--push requires a remote URL for an EMPTY GitHub repository.",
    )
    parser.add_argument("--text", default="HELLO", help="Text to draw (default: HELLO).")
    parser.add_argument("--year", type=int, required=True, help="Calendar year to draw in.")
    parser.add_argument(
        "--commits", type=int, default=10,
        help="Commits per lit day, from 1 to 50 (default: 10).",
    )
    parser.add_argument(
        "--out", type=Path, default=Path("customgraph-output"),
        help="Output directory (default: customgraph-output).",
    )
    parser.add_argument("--build", action="store_true", help="Create the local Git repository.")
    parser.add_argument("--remote", help="Remote URL of a new, empty GitHub repository.")
    parser.add_argument("--push", action="store_true", help="Push the generated history to --remote.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if not 1 <= args.commits <= 50:
            raise ValueError("--commits must be between 1 and 50.")
        rows, dates = contribution_dates(args.text, args.year)
        print_preview(rows, dates, args.text, args.year)
        total = len(dates) * args.commits
        if total > 10_000:
            raise ValueError(
                f"This would create {total:,} commits. Reduce --commits or use shorter text."
            )
        if not args.build:
            print("\nPreview only. Add --build to create the repository.")
            return 0

        name = git_config("user.name")
        email = git_config("user.email")
        validate_identity(name, email)
        count = build_repository(
            dates, args.commits, args.out, name, email, args.remote, args.push
        )
        print(f"\nCreated {args.out} with {count:,} dated commits.")
        print(f"Author: {name} <{email}>")
        if args.push:
            print("Pushed to origin/main.")
        elif args.remote:
            print(f"Remote added. Push with: git -C {args.out} push -u origin main")
        else:
            print("Create an EMPTY GitHub repository, add it as origin, then push main.")
        print(
            "GitHub counts these only when the author email is verified on your "
            "account and contribution rules are satisfied."
        )
        return 0
    except (ValueError, FileExistsError, subprocess.CalledProcessError) as error:
        print(f"CustomGraph: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
