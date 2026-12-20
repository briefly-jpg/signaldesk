# Design notes

SignalDesk is built as a small pipeline so each decision can be inspected:

1. `io.load_feedback` turns CSV or JSON rows into `Feedback` values.
2. `analysis.classify_topic` assigns a topic from editable term sets.
3. `analysis.score_urgency` returns both a bounded score and the signals that produced it.
4. `analysis.duplicate_pairs` compares token sets and keeps candidate pairs above a threshold.
5. `report.render_report` presents the results without changing the source records.

## Extension points

The current topic rules and duplicate score are deliberately modest. A useful extension can preserve the `Feedback` and `AnalyzedFeedback` shapes while replacing one analysis stage with a richer implementation. Possible directions include:

- semantic grouping for requests that use different words;
- language-aware topic labels and multilingual input;
- configurable topic taxonomies for different products;
- a pluggable scoring strategy with evaluation against reviewed examples;
- concise theme summaries that link back to the underlying feedback;
- adapters for issue trackers and feedback platforms, with explicit export controls.

Any richer analyzer should expose uncertainty, retain source IDs, and avoid silently merging records. Add a small reviewed fixture set before changing default behavior so improvements can be compared over time.

## Design principles

- **Traceable:** show why a score or label was assigned.
- **Reversible:** suggestions never rewrite or delete source feedback.
- **Private by default:** input stays local unless a user deliberately adds an external integration.
- **Useful without setup:** the baseline has no runtime dependencies or credentials.
