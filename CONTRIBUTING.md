# Contributing to pyfect

Thanks for your interest in contributing to pyfect.

pyfect is an opinionated project. Contributions are welcome — but only if they align with the project’s core philosophy: **explicitness, safety, and disciplined execution**.

---

## Guiding principles

When proposing changes or additions, keep these rules in mind:

* **No hidden side effects**
* **No silent concurrency**
* **No swallowed errors**
* **No implicit global state**

If a contribution makes code *shorter* but also *more dangerous*, it will likely be rejected.

---

## Scope

The core of pyfect is intentionally small.

Please avoid proposing:

* large abstractions in the core
* convenience helpers that obscure failure or concurrency
* decorator‑driven magic
* APIs that require deep runtime introspection

Utilities and extensions should be layered on top of the core and must preserve its guarantees.

---

## Process

* Open an issue before submitting large changes
* Be explicit about trade‑offs
* Prefer clarity over cleverness
* Expect discussion — design matters here

Start work from `dev` with a Pyfect issue. Include its number in the branch name,
such as `feature/38-effect-enhance`. The accepted prefixes for PRs into `dev` are
`feature`, `fix`, `docs`, `refactor`, `chore`, `test`, and `ci`.

Put the tracking issue on its own line in the PR description.

- Use `Refs #38` when the PR advances the issue.
- Use `Closes #38` when the PR completes the issue. Put `Closes #38` on its own
  line in a commit message too, so GitHub closes the issue when the commit reaches `main`.

Use **Create a merge commit** for work PRs into `dev` and promotions from `dev` into
`main`. A promotion can cover several issues.

For a hotfix, branch from `main` with a name like `hotfix/42-fix-cleanup`. Open a PR
into `main` from the Pyfect repository and put `Closes #42` in the description.

---

## Local checks and documentation

Use [uv](https://docs.astral.sh/uv/) with Python 3.13 to install the locked development dependencies and run the checks.

```sh
uv sync --locked --python 3.13
uv run --locked pre-commit install
uv run --locked pre-commit run --all-files
uv run --locked pytest
```

Run the type check on its own with `uv run --locked ty check --error-on-warning`.

Preview the documentation with `uv run --locked --only-group docs zensical serve` and check it with `uv run --locked --only-group docs zensical build --strict`. Read the Docs uses the GitHub integration to receive branch and tag updates. Its version settings and automation rules control which versions build and publish.

---

## Code of conduct

This project follows the Code of Conduct defined in `CODE_OF_CONDUCT.md`.

Be respectful. Be constructive. Assume good faith.
