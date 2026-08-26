# LLM Output Guard

[English](README.md) | [Español](README.es.md)

A strict JSON contract validator for language-model outputs. It can remove surrounding prose, validate a practical JSON Schema subset, reject invented fields, and return precise paths for every violation.

## Design goals

- Runs locally.
- Uses only the Python standard library.
- Requires no account, external service, or paid API.
- Produces deterministic output for the same input.
- States its limits instead of pretending to prove more than it can.

## Quick start
```bash
python -m pip install -e .
llm-output-guard examples/output.txt examples/schema.json
```
## Limits
Formal repairs never invent missing values. The validator intentionally supports a focused JSON Schema subset documented by the source code.
## Author
Carlos Perasso
