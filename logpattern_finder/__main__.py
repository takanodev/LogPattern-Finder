import sys
from typing import Iterable

from .core import aggregate_patterns


def _iter_lines(path: str) -> Iterable[str]:
    if path == "-":
        for line in sys.stdin:
            yield line
        return
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            yield line


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print("Usage: python -m logpattern_finder <logfile|->")
        return 2

    path = argv[0]
    stats = aggregate_patterns(_iter_lines(path))
    rows = sorted(stats.items(), key=lambda kv: kv[1].count, reverse=True)
    for fp, s in rows[:200]:
        pattern = " ".join(fp)
        print(f"{s.count:6d}  {pattern}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

