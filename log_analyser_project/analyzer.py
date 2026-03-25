import argparse
from pathlib import Path
from collections import Counter

LEVELS = ("ERROR", "WARNING", "INFO", "DEBUG")

def analyse_log(file_path: Path) -> dict:
    counts = Counter()
    total_lines = 0
    matched_lines = 0
    examples = {level: [] for level in LEVELS}

    with file_path.open("r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            upper_line = line.upper()

            matched = False
            for level in LEVELS:
                if level in upper_line:
                    counts[level] += 1
                    matched_lines += 1
                    matched = True
                    if len(examples[level]) < 3:
                        examples[level].append(line.strip())
                    break

            if not matched:
                counts["OTHER"] += 1

    return {
        "total_lines": total_lines,
        "matched_lines": matched_lines,
        "counts": counts,
        "examples": examples,
    }

def print_report(results: dict, source: Path) -> None:
    print("=" * 50)
    print(f"Log Analysis Report: {source.name}")
    print("=" * 50)
    print(f"Total lines: {results['total_lines']}")
    print(f"Matched log level lines: {results['matched_lines']}")
    print(f"Other lines: {results['counts'].get('OTHER', 0)}")
    print()

    for level in LEVELS:
        print(f"{level}: {results['counts'].get(level, 0)}")
    print()

    print("Example lines:")
    for level in LEVELS:
        if results["examples"][level]:
            print(f"\n{level}:")
            for example in results["examples"][level]:
                print(f"  - {example}")

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyse a log file and count ERROR/WARNING/INFO/DEBUG entries."
    )
    parser.add_argument("logfile", type=Path, help="Path to the log file to analyse")
    args = parser.parse_args()

    if not args.logfile.exists():
        raise SystemExit(f"Error: file not found -> {args.logfile}")

    results = analyse_log(args.logfile)
    print_report(results, args.logfile)

if __name__ == "__main__":
    main()
