# GitHub App smoke — Fix 0.1.3

Use `setup/github-app-0.1.3` as the base branch for this smoke. The neutral
`main` and the tutorial setup branches remain independent of this integration.

## Runtime and credentials

- The Fix wrapper calls the official workflow at
  `f1f8d6bae437c5fb8c449bb7b882a0d60b7f993d`, which installs Fix **0.1.3**.
- Gateway must approve that full official workflow reference. The Gateway image
  commit and the public release/template commit are different identifiers.
- Install the DocMeThis Fix GitHub App on `DocMeThis/docmethis-playground`.
- Configure repository Actions secrets `DOCMETHIS_FIX_API_KEY` and
  `OPENCODE_API_KEY`. The Gateway account must authorize this repository's owner.
- The project uses the built-in `opencode_responses` API profile and `responses`
  policy. In Fix 0.1.3 this selects `gpt-6-luna` through OpenCode Go's Responses
  API, with the runtime's session header support. The OpenCode account must
  permit that model. Credentials stay in GitHub secrets.

The separate Check workflow uses the public **0.2.0** action, runs read-only and
also runs when the App pushes its correction. CI installs its own runtime; the
local tutorial virtual environment and lockfile do not select the CI version.

## Publish the trusted setup first

The official workflow reads API configuration from the PR's **base commit**.
Commit and push the setup before creating the smoke PR. From this branch:

```bash
git add .github/workflows/docmethis-fix.yml \
  .github/workflows/docmethis-check.yml pyproject.toml \
  docs/github-app-smoke.md docs/github-app-smoke.patch README.md .gitignore
git commit -m ":wrench: prepare Fix 0.1.3 GitHub App smoke"
git push --set-upstream origin setup/github-app-0.1.3
```

## Create one fixable finding

Create an internal feature branch from the published setup:

```bash
git switch -c smoke/github-app-0.1.3
git apply --check docs/github-app-smoke.patch
git apply docs/github-app-smoke.patch
python3 -m unittest discover -s tests -v
git add demo_shop/pricing.py
git commit -m ":test_tube: add a fixable Returns smoke case"
git push --set-upstream origin smoke/github-app-0.1.3
```

On GitHub, open a PR with:

- **base:** `setup/github-app-0.1.3`;
- **compare:** `smoke/github-app-0.1.3`.

The patch removes only the `Returns` section from
`demo_shop.pricing.calculate_total`. The expected finding is **DMT-3001**; the
function's signature and behavior stay intact. The Fix scope is `diff` and the
generation concurrency is one to keep this first run focused.

## Expected result

1. The initial **Check documentation** job reports DMT-3001.
2. The official Fix job installs 0.1.3, obtains Gateway authorization, generates
   and validates a Returns correction, then obtains the GitHub App publication token.
3. `docmethis-fix[bot]` commits and pushes the documentation-only correction to
   the **same feature branch**.
4. Check runs on the new commit and passes; Fix skips its own bot event.
5. Inspect `rapport.json`, `fix-result.json` and `fix.patch` in the
   `docmethis-fix-results` artifact, plus the token-revocation step.

Keep the run URL and correction commit as the end-to-end App evidence. Model
output is not asserted word for word. If retrying on the same PR, create a new
human commit that removes the corrected Returns section again.
