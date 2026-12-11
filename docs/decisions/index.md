# Decision records

Every design question that is settled gets a record here. Records are numbered,
dated and immutable once accepted: to change a decision, add a new record that
supersedes the old one and update the old one's status line.

A record is not a specification page. It explains *why*, states the trade-off,
and names what was rejected. `docs/spec/` describes *what* the behaviour is.

## Index

| #    | Title                                        | Status     |
| ---- | -------------------------------------------- | ---------- |
| 0001 | Hybrid brace and indentation blocks          | Accepted   |
| 0002 | Optional semicolons and tail values          | Accepted   |
| 0003 | Integer widths                               | Accepted   |
| 0004 | Two-channel error model                      | Accepted   |
| 0005 | No lifetime syntax in v1                     | Accepted   |
| 0006 | LLVM as an optional backend                  | Accepted   |
| 0007 | Separate language and toolchain repositories | Accepted   |

## Writing a record

Copy an existing record, take the next number, and fill in every section.
A record with an empty "Alternatives considered" section is rejected: if there
was no alternative, there was no decision.
