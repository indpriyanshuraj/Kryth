# Contribution workflow

The full rules live in [`CONTRIBUTING.md`](https://github.com/indpriyanshuraj/Kryth/blob/main/CONTRIBUTING.md).
This page is the short version with the commands.

## 1. Pick or open an issue

Design questions belong in an issue before they belong in a pull request. If
your change settles an open question, say so in the issue first.

## 2. Branch from `develop`

```bash
git switch develop
git pull
git switch -c feat/range-patterns
```

Branch names: `feat/<slug>`, `fix/<slug>`, `chore/<slug>`, `docs/<slug>`,
`refactor/<slug>`, `test/<slug>`, `perf/<slug>`, `ci/<slug>`.

## 3. Commit with a sign-off

```bash
git commit -s -m "feat(spec): define range patterns"
```

`-s` adds `Signed-off-by`. Add the rest of the trailer block by hand; see
[commits](commits.md).

## 4. Check locally

```bash
python tools/conformance.py --list
python tools/check_changelog.py --self
cd docs && npm ci && npm run docs:build
```

## 5. Open the pull request against `develop`

Title in Conventional Commits, because it becomes the squash commit:

```text
feat: add range patterns to the grammar
```

## 6. Merge

Squash-merge into `develop`. `develop` is squash-merged into `main` as a single
commit per release cycle, with `CHANGELOG.md` and the documentation updates
included in it.

## What gets a pull request sent back

- Mixing unrelated changes.
- A behaviour change with no documentation change.
- A settled design question with no decision record.
- Invented syntax that the specification does not define.
- A personal email address or a secret in the diff.
