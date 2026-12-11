# AGENT.md

Instructions for automated agents and for humans who want the same map. This
file is the entry point: read it before touching anything.

## What this repository is

`Kryth` is the **language**: specification, decision records, conformance
suite, standard library sources and examples.

`Nexil` (https://github.com/indpriyanshuraj/Nexil) is the **toolchain**:
lexer, parser, type checker, IR, bytecode VM, LLVM backends, CLI, package
manager, formatter, linter, language server.

Do not put toolchain code here. Do not put language rules in the toolchain
repository without a decision record here first.

## Sources of truth, in order

1. `docs/decisions/` — settled decisions. A decision record wins over prose
   anywhere else, and over this file.
2. `docs/spec/` — normative behaviour derived from those decisions.
3. This file — process, conventions, commands.
4. `docs/guide/`, `README.md`, `examples/` — orientation only. Never normative.

If two sources disagree, say so and open a pull request that fixes the lower
one. Do not silently pick a side in code.

## The one rule that matters most

**Do not invent language behaviour.** If the specification is silent on
something, the correct output is a proposed decision record plus a question,
not a plausible-looking implementation. Kryth is being specified deliberately;
an invented rule costs more than a missing feature.

## Repository map

```text
docs/spec/            normative specification
  index.md            scope and reading order
  lexical.md          source encoding, tokens, comments, literals
  grammar.md          EBNF grammar, blocks, statements, expressions
  types.md            primitive and composite types, inference, numerics
  memory.md           ownership, borrows, lifetimes, allocators
  errors.md           Result, Option, ?, exceptions, panics
  modules.md          packages, module paths, visibility, imports
  execution.md        VM, AOT, JIT, hybrid, execution annotations
docs/decisions/       ADR-style records, numbered, immutable once accepted
docs/guide/           tutorial material
docs/platform/        linux, macos, windows, android, termux
docs/contributing/    workflow, commits, signing, style
tests/conformance/    one directory per case: main.kryth + expected.txt
stdlib/               standard library sources in Kryth
examples/             small illustrative programs
tools/                conformance.py, check_changelog.py
```

## Commands

Nothing here compiles Kryth. These are the checks this repository owns:

```bash
python tools/conformance.py --list        # suite layout is valid
python tools/conformance.py --run <nexil> # run the suite against a compiler
python tools/check_changelog.py --self    # changelog parses
cd docs && npm ci && npm run docs:build   # docs build
```

Markdown lint and local-link checking run in CI; run them locally with the
`markdownlint-cli2` and `lychee` binaries if you have them.

## Branches

| Branch    | Use                                                         |
| --------- | ----------------------------------------------------------- |
| `main`    | Tested state. Squash-merged from `develop`. Never committed to directly. |
| `develop` | Integration. All pull requests target this branch.          |
| `<type>/<slug>` | Work branches, deleted after merge.                    |

Branch names: `feat/<slug>`, `fix/<slug>`, `chore/<slug>`, `docs/<slug>`,
`refactor/<slug>`, `test/<slug>`, `perf/<slug>`, `ci/<slug>`, `build/<slug>`,
`revert/<slug>`.

## Commits and pull requests

Conventional Commits everywhere. Pull request titles become the squash commit
on `main`, so they must parse:

```text
feat: add range patterns to the parser
chore: bump vitepress
fix(lexer): handle CRLF at end of file
```

Every commit carries a trailer block. **The block below is an example of the
identity this repository uses today; it is not a rule for your fork.** If you
fork this project or contribute from another account, sign off with your own name
and your own GitHub noreply address. The shape of the block is what matters, not
these particular lines:

```text
Co-authored-by: Priyanshu Raj <243560345+indpriyanshuraj@users.noreply.github.com>
Co-authored-by: sarvam-agents[bot] <330910099+sarvam-agents[bot]@users.noreply.github.com>
Signed-off-by: Priyanshu Raj (bot) <351790193+indpriyanshuraj-bot@users.noreply.github.com>
```

- `Signed-off-by` is mandatory and must be yours. It is the Developer
  Certificate of Origin: you are certifying that you have the right to submit
  the work under the project licence.
- `Co-authored-by` credits everyone who wrote the change, including automated
  agents. One line per co-author.
- `Reviewed-by` is optional, and only when a named reviewer actually reviewed the
  change.
- **Never use a personal email address**, in a commit, a file, a log or an issue.
  Use the `@users.noreply.github.com` address of the account that made the
  commit; a personal address cannot be removed from public history once pushed.

Full detail: [`docs/contributing/commits.md`](docs/contributing/commits.md).

## Before merging a pull request

A pull request is merged by someone who has read everything attached to it.
Automated reviewers comment too, and their comments are not decoration.

1. **Every CI job is green.** A red job is never merged "because the failure is
   unrelated". Either fix it, or say in the pull request why the check itself is
   wrong, and fix the check in the same change.
2. **Read every review comment**, human or automated (Codex, Copilot and
   friends). The automated ones are frequently right about edge cases.
3. **Answer each one**, and say which of the three you did:
   - fixed it, in a new commit on the same branch;
   - fixed it differently, with the reason the alternative is better;
   - declined it, with something a reader can check: a decision record, a
     specification line, or a measurement.
4. **Resolve the thread** once it is addressed. An unresolved comment is an
   unaddressed comment.
5. **Re-run CI after the last commit.** The merge happens on a green run of the
   final commit, not of an earlier one.

A suggestion that turns out to be wrong still gets an answer: the next reader
will have the same question.

## Signed commits

Two supported paths, both documented in
[`docs/contributing/signing.md`](docs/contributing/signing.md):

- **Local, human:** SSH or GPG signing key registered to the account,
  `commit.gpgsign = true`, then `git push`.
- **API, automation:** GraphQL `createCommitOnBranch` (branch-on-commit) or
  `PUT /repos/{owner}/{repo}/contents/{path}`. GitHub signs these, so they are
  Verified without any local key.

`main` is expected to be Verified end to end. Squash merges performed by GitHub
are signed by GitHub, so a clean `main` does not require every branch commit to
be signed — but signing them is preferred.

## Before you open a pull request

- [ ] Branch from `develop`, named `<type>/<slug>`.
- [ ] `CHANGELOG.md` has an entry under `Unreleased` for any behaviour or public
      surface change.
- [ ] The relevant `docs/` page is updated in the same pull request.
- [ ] A decision record is added if the change settles a previously open
      question.
- [ ] No invented syntax: every new rule cites a decision record.
- [ ] No secrets, tokens, private paths or personal email addresses.

## CI/CD map

| Workflow                        | Trigger                     | Does                                     |
| ------------------------------- | --------------------------- | ---------------------------------------- |
| `.github/workflows/ci.yml`      | push to `main`/`develop`, PRs | markdown lint, offline link check, docs build, conformance layout, changelog check |
| `.github/workflows/docs.yml`    | push to `main` (docs paths) | build VitePress and deploy to GitHub Pages |
| `.github/workflows/conformance.yml` | manual dispatch         | run `tests/conformance/` against a Nexil binary |

The `pr-title` job in `ci.yml` enforces Conventional Commit pull request titles.
The `changelog` job fails a pull request into `main` that does not touch
`CHANGELOG.md`.

Repository settings CI depends on, which code cannot set:

- Pages source must be **GitHub Actions**, for `docs.yml` to deploy.
- Branch protection on `main`: require the `ci` checks, linear history,
  no direct pushes.

## Security and conduct reporting

Private vulnerability reporting is **enabled** on this repository. Use
<https://github.com/indpriyanshuraj/Kryth/security/advisories/new> for security
issues and for Code of Conduct incidents (mark the latter as a conduct report).
The form is visible only to maintainers.

Public issues are fine for everything else, including design questions and
"this looks wrong" reports about the specification. Never put a secret, a
token, a private path or someone else's personal information in an issue.

## Platform policy in one paragraph

Kryth is platform-independent; platform behaviour lives in Nexil and the
standard library. Android and Termux are supported environments with the same
language, never a dialect. Termux support means prebuilt `aarch64-linux-android`
binaries published with every Nexil release, not a separate build for users to
compile themselves.
