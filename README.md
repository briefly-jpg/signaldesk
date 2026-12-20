# SignalDesk

**Turn a pile of feedback into a clear next step.**

SignalDesk is a local-first command-line tool for organizing product feedback from CSV or JSON files. It cleans up records, assigns explainable topic and urgency labels, finds likely duplicates, and creates a Markdown report your team can review together.

No account, hosted service, or API key is required. Your input stays on your machine.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m pip install -e .
signaldesk analyze examples/feedback.csv --out report.md
```

Open `report.md` to see an overview, topic breakdown, prioritized items, and possible duplicates. To print the report instead:

```bash
signaldesk analyze examples/feedback.csv
```

JSON input is supported too:

```bash
signaldesk analyze examples/feedback.json --out report.md --top 8
```

## Input format

CSV headers are case-insensitive. `text` is required; `id`, `date`, and `source` are optional. JSON can be an array of objects or an object with a `feedback` array.

```csv
id,date,source,text
F-101,2026-04-12,Support,"I cannot export my invoices as a PDF."
F-102,2026-04-13,Community,"Please add dark mode to the mobile app."
```

Missing IDs are generated. Blank feedback is skipped. Dates are preserved as supplied.

## What it does

- **Topic labels:** groups feedback into themes such as billing, performance, mobile, and accessibility using a small, editable rule set.
- **Urgency score:** ranks records using transparent signals such as explicit blockers, crash language, and time-sensitive wording. Every score includes a short explanation.
- **Duplicate hints:** surfaces likely repeated requests with token similarity. These are suggestions for a human to confirm, not automatic merges.
- **Markdown report:** produces a shareable summary with counts, top themes, priority items, and duplicate pairs.
- **Local by default:** reads local files and writes the report where you choose.

The baseline favors clarity over pretending to understand every message. Uncertain feedback is labeled `other`, and every heuristic is visible in the source.

## Commands

```text
signaldesk analyze INPUT [--out FILE] [--top N] [--threshold FLOAT]
```

`--threshold` controls the minimum token similarity for duplicate hints (default `0.58`, range `0` to `1`). `--top` controls how many priority items appear (default `10`).

## Project map

```text
src/signaldesk/   CLI, input loading, analysis, and report rendering
examples/         Small sample datasets
tests/            Unit tests for the core behavior
docs/             Design notes and contribution guide
```

## Extending SignalDesk

The analysis pipeline is intentionally split into small functions: loading, classification, scoring, duplicate detection, and rendering. That makes it straightforward to add stronger language understanding while keeping the report format and human review flow stable. See [the design notes](docs/design.md) for extension points and [the contribution guide](CONTRIBUTING.md) for project conventions.

## Privacy

SignalDesk does not make network requests. Feedback can contain sensitive information, so review and redact input before sharing generated reports. See [SECURITY.md](SECURITY.md) for reporting security concerns.

## License

MIT. See [LICENSE](LICENSE).
