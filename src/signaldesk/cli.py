"""Command line entry point."""

import argparse
import sys
from pathlib import Path

from .analysis import analyze, duplicate_pairs
from .io import load_feedback
from .report import render_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="signaldesk", description="Organize product feedback into explainable themes and priorities.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    command = subparsers.add_parser("analyze", help="analyze a CSV or JSON feedback export")
    command.add_argument("input", type=Path, help="path to .csv or .json input")
    command.add_argument("--out", type=Path, help="write Markdown report to this path (default: stdout)")
    command.add_argument("--top", type=int, default=10, help="number of priority items to include (default: 10)")
    command.add_argument("--threshold", type=float, default=0.58, help="minimum duplicate similarity from 0 to 1 (default: 0.58)")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.top < 0:
        parser.error("--top must be zero or greater")
    if not 0 <= args.threshold <= 1:
        parser.error("--threshold must be between 0 and 1")
    try:
        feedback = load_feedback(args.input)
        result = render_report(analyze(feedback), duplicate_pairs(feedback, args.threshold), args.top)
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(result, encoding="utf-8")
            print(f"Wrote report to {args.out}")
        else:
            print(result)
    except (OSError, ValueError) as error:
        print(f"signaldesk: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
