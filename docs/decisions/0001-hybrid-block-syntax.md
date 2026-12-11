# 0001. Hybrid brace and indentation blocks

- **Status:** Accepted
- **Date:** 2026-12-11
- **Deciders:** project owner
- **Supersedes:** —

## Context

The language should be readable to people coming from Python
and to people coming from Rust, Swift or JavaScript. Supporting both brace and
indentation blocks was proposed, with the requirement that both forms mean
exactly the same thing.

The naive implementation is two grammars, or a parser full of lookahead that
guesses from newlines. Both were rejected during review: two grammars diverge
over time, and guessing produces the class of bug where a newline silently
changes meaning.

## Decision

One grammar, two surface forms. The lexer normalises
indentation blocks into the same block tokens that braces produce, so the parser
only ever sees one form and the AST never records which style was written.

- A block opens with `{`, or with `:` followed by an indented line.
- The off-side rule is suspended inside `(`, `[` and `{`.
- Tabs count as the next multiple of four columns; mixed indentation on one line
  is an error.
- Braces and indentation may not be mixed within one block.
- The formatter can emit either style from the same AST, and normalises per
  file.

## Consequences

Positive: one grammar to maintain, one AST, one set of
diagnostics, and the formatter gets both output styles for free. The parser is
indentation-agnostic, so a formatter bug cannot change meaning.

Negative: the lexer owns a real piece of language semantics and must be tested
as carefully as the parser. Continuation rules must be written down and enforced
(see the specification), because "newline ends the statement unless ..." is the
one place where a newline can still change meaning.

Neutral: mixing styles across a file is allowed; the formatter picks one.

## Alternatives considered

- **Braces only.** Simpler, but rejects the readability goal for people who
  prefer Python-style layout.
- **Indentation only.** Simpler still, but makes multi-line expressions and
  closures painful, and there is no good story for one-line blocks.
- **Two grammars.** Rejected: guaranteed divergence.
- **Parser-level heuristics on newlines.** Rejected: this is exactly the
  fragile-guess approach the design brief forbids.
