---
type: story
id: 1
title: Collections
parent: epic-csv
covers: [REQ-01]
context: [SPEC.md]
after: []
refined: true
hitl: false
risk: low
---
# Collections

## Description

CSV callers need fields to stay under the intended labels. Reject set-like collections and binary views at each collection boundary before their contents can be interpreted as labels, records or cells.

## Requirements

- **REQ-01 — Headers** IF headers are a `collections.abc.Set` or `memoryview`, THEN `to_csv` shall raise `CsvExportError` before iterating them.
- **REQ-01 — Row collection** IF the outer rows argument is a `collections.abc.Set` or `memoryview`, THEN `to_csv` shall raise `CsvExportError` before iterating it.
- **REQ-01 — Individual row** IF any row is a `collections.abc.Set` or `memoryview`, THEN `to_csv` shall raise `CsvExportError` before iterating that row.
- **REQ-01 — Order** WHEN callers supply valid lists, tuples or one-shot generators at any of these positions, `to_csv` shall preserve the supplied order throughout the table.
- **REQ-01 — Values** WHEN callers export supported cells, `to_csv` shall preserve their existing CSV representations.

## Invariants & Boundaries

Keep the rewound UTF-8 stream, table limits and existing validation for labels, widths, values and invalid collection types. Add no dependencies.

## Verification

Run `python3 -B -m unittest -v` from the project root. Exercise the public API with each invalid collection in isolation.

| Case | Input | Expected result |
| --- | --- | --- |
| REQ-01 · Set-like inputs | Repeat each position for set, frozenset and dictionary keys. Use two valid labels for headers, two distinct valid two-field tuples for outer rows, or two valid fields for a row following a valid row. Keep the table two columns wide. | Each call raises `CsvExportError` even though all widths and contents are valid. |
| REQ-01 · Binary views | Use a two-byte memoryview for headers and for one row in a two-column table. Use an empty memoryview as outer rows. | Each call raises `CsvExportError`. The empty view rules out a failure on an integer row. |
| REQ-01 · Early rejection | Also pass a two-by-two memoryview whose subviews cannot be iterated in each position. | Each call raises `CsvExportError` before view iteration can fail. Ordinary byte headers alone could fail label validation. |
| REQ-01 · Order | Export labels tag, qty and records Desk, 20 then Chair, 3. Exercise lists, tuples and generators in each position. | Read immediately, decode UTF-8 and parse with a CSV reader. Expect exactly the header and both records in that order, with quantities as text. Retain the existing exact-byte check. |
| REQ-01 · Values | Round-trip comma-containing text, finite numbers, booleans, dates, naive datetimes and None. | Parsed fields retain literal text, decimal strings, lowercase booleans, ISO dates and times, and the empty field respectively. |

## References

- Parent — _bmad-output/epic-csv/epic-csv.md, Requirements and Done when
- Approved specification — SPEC.md, CSV collection boundaries
- Tracker — [Issue 1](https://github.com/stef-k/bmad-delivery-pilot/issues/1), CSV collection boundaries

## Notes

- Decision: 2026-12-31 — Apply the approved collection rule to the entire Set interface, including dictionary keys, and to memoryview at all three positions. Matching widths isolate collection rejection from shape errors.
- Decision: 2026-12-31 — Retain low risk because the change concerns input validation in a single exporter with an existing ordered-output check.
