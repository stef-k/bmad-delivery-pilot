---
type: story
id: 1
title: Quoting
covers: [REQ-01]
refined: true
---
# Quoting

## Requirements

- **REQ-01** — WHEN the test calls `core.csv_export.to_csv`, it shall supply a UTF-8 field containing a comma, a literal double quote and an embedded CRLF together in a record followed by another record.
- **REQ-01** — WHEN the exporter returns its rewound byte stream, the test shall parse it as UTF-8 CSV without translating newlines.
- **REQ-01** — IF the complete parsed table differs from the original header and data records in any field, row boundary or order, THEN the test shall fail.

## Verification

Run `python3 -B -m unittest -v`. The suite passes with the new test discovered. For example, a cell containing `Café, "hello"\r\nworld` (where `\r\n` denotes an actual CRLF) must round-trip exactly, with the following record still separate.

## References

- Parent — `_bmad-output/epic-quoting/epic-quoting.md`, Requirements and Done when

## Notes

- Decision: 2026-12-31 — The owner approved this story as the sole specification for [issue #3](https://github.com/stef-k/bmad-delivery-pilot/issues/3). Add one Python standard library `unittest` in `test_quoted_csv.py`. Keep product code, dependencies, workflows and settings unchanged.
