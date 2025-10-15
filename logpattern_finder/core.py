import re
from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple


TOKEN_RE = re.compile(r"[A-Za-z_]+|[0-9]+|0x[0-9A-Fa-f]+|[\-:./]+|[^\w\s]|")
NUM_RE = re.compile(r"^(?:\d+|0x[0-9A-Fa-f]+)$")
UUIDISH_RE = re.compile(r"^[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}$")


def tokenize(line: str) -> List[str]:
    return [t for t in re.findall(r"[A-Za-z_]+|0x[0-9A-Fa-f]+|\d+|[/:.\-]+|[^\w\s]", line) if t]


def fingerprint(tokens: List[str]) -> Tuple[str, ...]:
    fp: List[str] = []
    for t in tokens:
        if NUM_RE.match(t):
            fp.append("<NUM>")
        elif UUIDISH_RE.match(t):
            fp.append("<UUID>")
        else:
            fp.append(t.lower())
    return tuple(fp)


@dataclass
class PatternStat:
    count: int
    first: str
    last: str


def aggregate_patterns(lines: Iterable[str]) -> Dict[Tuple[str, ...], PatternStat]:
    stats: Dict[Tuple[str, ...], PatternStat] = {}
    for line in lines:
        line = line.rstrip("\n")
        if not line:
            continue
        fp = fingerprint(tokenize(line))
        if fp in stats:
            s = stats[fp]
            s.count += 1
            s.last = line
        else:
            stats[fp] = PatternStat(count=1, first=line, last=line)
    return stats

