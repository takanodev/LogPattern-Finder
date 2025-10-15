LogPattern Finder
=================

A small solo tool to scan log files and surface repeating line patterns. It groups similar lines using token-aware fingerprints, shows counts, examples, and can ignore timestamps/IDs.

Why
----
- Quickly see dominant errors or noisy spam across large logs.
- Collapse near-duplicates (e.g., different request IDs, PIDs) into one pattern.

Features
--------
- Tokenization with simple heuristics (words, numbers, symbols).
- Pattern fingerprinting: replace volatile tokens (numbers, hex, UUID-like) with placeholders.
- Aggregation with counts and first/last seen examples.
- CLI for files and stdin.

Roadmap
-------
- Configurable ignore rules per project.
- Output as JSON or CSV.
- Rank by burstiness in time windows.
- Optional colorized preview.

Quick Start
----------
- Install: no packaging yet; just run via `python -m logpattern_finder`.
- Examples:
  - `python -m logpattern_finder sample.log`
  - `cat sample.log | python -m logpattern_finder -`

Notes
-----
- This is a spare-time project; functionality will grow iteratively.

