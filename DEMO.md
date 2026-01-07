# Running the demo in Codespaces ✅

You can run this project easily inside a GitHub Codespace or any VS Code devcontainer.

1. Open the repository in a **Codespace** or run it locally using the **Remote - Containers** devcontainer.
2. The devcontainer will install dependencies automatically via:

```bash
pip install -r requirements.txt
```

3. To run a quick headless demo (reproduces the notebook EDA and prints summaries):

```bash
# Use --data-dir to point to a data folder, or set RUN_DEMO_DATA_DIR env var
python run_demo.py --data-dir data
# or
RUN_DEMO_DATA_DIR=data python run_demo.py
```

4. To open the notebook interactively, start Jupyter Lab and forward port 8888 in Codespaces:

```bash
jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --allow-root
```

Files added for the demo:

- `requirements.txt` (pandas, numpy, openpyxl, jupyterlab, pytest) 🔧
- `run_demo.py` (simple script reproducing `code/eda.ipynb`) 🔧
- `.devcontainer/devcontainer.json` (Codespaces/devcontainer configuration) 🔧

## Troubleshooting & step-by-step run guide 🧭

1) Create a branch and push the changes:

```bash
git checkout -b ci/run-demo
git add .
git commit -m "chore(ci): add demo script, tests and CI"
git push -u origin ci/run-demo
```

2) Open a PR against `main` (GitHub UI or `gh` CLI):

```bash
gh pr create --title "chore(ci): add demo workflow + devcontainer and demo script" --base main --body "Adds demo script, devcontainer and workflow to run demo and tests"
```

3) Watch the GitHub Actions run in the repository's Actions tab. Look for the `Run demo` workflow and the `Run tests` step.

4) If the workflow fails, common quick fixes I prepared (apply one and push to the branch):

- If the install step fails with a build error for a dependency, try pinning the problematic package version in `requirements.txt` (e.g. `pandas==2.3.2`), then push.
- If `openpyxl` import fails during `pd.read_excel`, ensure `openpyxl` is in `requirements.txt` (it's included already) and that the CI runner used the proper Python version (we set 3.12).
- If tests fail with an exception raising `FileNotFoundError: Missing data files`, ensure the workflow checked out the repository (the workflow includes `actions/checkout@v4`) and that the `data/` files are present in the repo.
- If parsing errors occur in `run_demo.py`, check the logs for the offending row and I can add defensive parsing or skip-bad-rows logic.

5) Re-run the workflow by pushing commits to the PR; I can watch logs and propose fixes.

> Tip: If you want me to apply any specific fix automatically, say which failure you'd like me to prepare (dependency pin, parsing tolerance, or workflow changes) and I'll add the patch to this branch so you can push it.

> If you prefer, I can additionally prepare a small `apply-ci-fixes.sh` script with a set of ready-to-apply patches to quickly iterate on failures.

> NOTE: A polished PR description is available at `.github/PR_BODY.md` — you can copy this into the PR description or run the suggested `gh pr edit` command to apply it directly.

Wed Jan  7 10:34:48 UTC 2026 — trigger CI
