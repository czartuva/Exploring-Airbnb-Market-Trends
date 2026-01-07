<!-- Short PR template to make PRs clearer and more professional -->

## Summary

Briefly describe what this PR does and why it is needed.

## Changes

- List of important changes (files, features, fixes).

## How to test locally

1. Pull the branch
2. Install dependencies: `pip install -r requirements.txt`
3. Run demo: `python run_demo.py`
4. Run tests: `pytest -q`

## CI / Checks

- The `Run demo` workflow will install dependencies and run the demo + tests.
- If it fails, an automated PR may be opened to pin dependencies; see `apply-ci-fixes.sh`.

## Checklist

- [ ] I ran the demo locally and it completed
- [ ] Tests pass locally (`pytest -q`)
- [ ] Changes are documented in `DEMO.md` or `README.md` if applicable

## Notes

Anything the reviewer should be aware of (warnings, trade-offs, TODOs).

---
*Thank you for your contribution!*