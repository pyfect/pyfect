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
