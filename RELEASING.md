# Release Process

BabelBetes is published on PyPI and documented with MkDocs + mike. A release updates both the package and the versioned documentation. The process is split into a test release and a real release, so nothing reaches PyPI by accident.

## Setup

- **Version:** `setuptools-scm` derives the version from git tags. No version is hardcoded. Tag `v1.2.3` → package version `1.2.3`.
- **Docs:** `mike` commits versioned docs to the `gh-pages` branch. The slots `develop` and `test` are overwritten on every deploy; release versions (`v1.2.3`) stay.
- **PyPI auth:** OIDC trusted publishing, no stored secrets. PyPI trusts GitHub Actions from `nudgebg/babelbetes` (and the fork `janvv/babelbetes`). The trusted publisher on PyPI must name `2_release.yml`, on TestPyPI `1_test_release.yml`.

## Workflows

| File | Trigger | What it does |
|---|---|---|
| `0_test.yml` | Push or PR to `develop` | Tests, build docs; on push (not PR) deploy docs to `/develop` |
| `1_test_release.yml` | Manual (Actions → Test Release → Run workflow) | Tests, docs to `/test`, build with the current dev version (`+local` stripped, e.g. `0.0.11.dev5`), publish to TestPyPI |
| `2_release.yml` | GitHub release published | Tests, docs as `vX.Y.Z` with alias `latest` (set as default), build, publish to PyPI |

## Making a Release

1. Run **Test Release** on GitHub and check `/test` and the TestPyPI package.
2. Create a GitHub release with a new tag `vX.Y.Z` (only `X.Y.Z` is supported), on GitHub under Releases → Draft a new release, or:

   ```bash
   gh release create v1.2.3 --target main --generate-notes
   ```

3. Publishing the release starts `2_release.yml`: tests → docs → PyPI.

Pushing a tag alone does **not** release anything; only a published GitHub release does.

## Testing Locally (no GitHub)

```bash
mkdocs serve                                              # live docs preview
SETUPTOOLS_SCM_PRETEND_VERSION=1.2.3rc1 python -m build  # build package
twine check dist/*                                        # validate
twine upload --repository testpypi dist/*                 # upload to TestPyPI
```
