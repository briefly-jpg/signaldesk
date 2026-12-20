# Contributing

Thanks for helping make feedback easier to understand. Small, focused changes are welcome.

## Local setup

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -e .
```

Run the example from the repository root:

```bash
signaldesk analyze examples/feedback.csv --out report.md
```

## Before opening a pull request

- Keep the standard library as the only runtime dependency unless there is a clear need.
- Add or update tests when changing analysis behavior.
- Keep labels and scores explainable, and preserve the original feedback text.
- Include a short example in the docs when adding an input format or option.
- For analysis changes, describe what cases improve and where the approach remains uncertain.

## Good first contributions

- Add configurable topic rules from a small TOML file.
- Improve duplicate comparison for short records and common product vocabulary.
- Add multilingual fixtures and language-aware normalization.
- Create a reviewed sample set and a simple evaluation command.
- Add a safe adapter for one feedback export format.

Please do not include real customer feedback in issues, examples, or test fixtures.
