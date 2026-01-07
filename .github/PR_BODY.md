**Summary**

- Adds a small demo script `run_demo.py` that reproduces the notebook EDA and prints summaries.
- Adds a devcontainer configuration for Codespaces (`.devcontainer/devcontainer.json`) that installs dependencies on create.
- Adds a GitHub Actions workflow (`.github/workflows/run-demo.yml`) that installs dependencies and runs the demo + tests on push/PR.
- Adds a smoke test (`tests/test_run_demo.py`) and a helper script to apply common CI fixes (`apply-ci-fixes.sh`).
- Adds an automated workflow (`.github/workflows/auto-apply-ci-fixes.yml`) that proposes dependency pins when CI fails.

**How to verify locally**

1. git checkout ci/run-demo
2. pip install -r requirements.txt
3. python run_demo.py
4. pytest -q

**CI expectations**

- The `Run demo` workflow will install dependencies and run the demo and tests.
- If CI fails due to dependency build issues, an automated PR may open with pinned versions; see `apply-ci-fixes.sh`.

**Checklist**

- [ ] Demo ran locally
- [ ] Tests pass locally (`pytest -q`)
- [ ] CI passes (Actions)

**Notes**

- I tested the demo locally and `pytest` passed. If CI fails, I will iterate on pins or parsing fixes and update the branch/PR until it passes.
