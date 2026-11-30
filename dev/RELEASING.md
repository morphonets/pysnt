# Releasing PySNT

Checklist for publishing a PySNT release to PyPI. Written after the 5.0.90 release.
The sync details live in [README.md](README.md#keeping-pysnt-in-sync-with-snt) and
[scripts/README.md](scripts/README.md).

## Versioning

- PySNT `major.minor` matches the SNT release it targets. The patch is independent
  (5.0.90 targets SNT 5.0.90, but a PySNT-only fix could be 5.0.91)
- Version lives in `__version__` in `src/pysnt/__init__.py` (`pyproject.toml` reads it).
  There is no setuptools_scm: the git tag does not set the version
- PyPI never accepts the same version twice, even after deletion. A broken upload means
  a new version

## 0. Prerequisites

- The targeted SNT version is released and resolves from Maven. Check SNT availability at
  `https://maven.scijava.org/content/groups/public/org/morphonets/SNT/`
- JDK 21, and pixi (`pixi install`). Environments: `test` (lean env.), `dev` (all,
  napari, needs macOS 14+), `docs`, `release` (build and twine)
- A PyPI API token for the `pysnt` project (`pypi-...` string, shown only once at creation)

## 1. Sync with SNT

```bash
# Clear jgo caches to ensure no old jar is served
rm -rf ~/.jgo ~/.cache/jgo

# Point PySNT at the release
#   src/pysnt/_endpoints.py        DEFAULT_SNT_VERSION = "X.Y.Z"
#   dev/scripts/snt_inventory.py   DEFAULT_ENDPOINT   = "org.morphonets:SNT:X.Y.Z"
#   docs/install.md                snt_version example

python dev/scripts/snt_inventory.py                 # new/removed/deprecated classes
python dev/scripts/sync_module_lists.py             # dry run
python dev/scripts/sync_module_lists.py --apply     # edit class_policy.toml first to override
python dev/scripts/extract_class_signatures.py --all-classes --prune -v
python dev/scripts/generate_stubs.py --overwrite -v
# Javadoc jar: (cd SNT && mvn javadoc:jar), copy target/SNT-X.Y.Z-javadoc.jar to dev/scripts/
python dev/scripts/deploy.py --force-enhanced-docs
pixi run -e test pytest tests -q
```

New SNT packages need a module first (`dev/create_module.py`), see [README.md](README.md).

## 2. Set the version and commit

1. Set `__version__` in `src/pysnt/__init__.py` (drop any `.devN` suffix)
2. Commit and push. Wait for CI: tests, lowest dependencies, docs, wheel build
3. Tag the exact commit that will be built and push the tag:

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

Commit everything (pixi files included) before tagging. Do not move a pushed tag.

## 3. Build and check

```bash
pixi run -e release build      # rm -rf dist, python -m build, twine check
```

Test wheel in a clean environment:

```bash
python -m venv /tmp/t && /tmp/t/bin/pip install dist/*.whl
/tmp/t/bin/python -c "import pysnt; print(pysnt.__version__)"
```

## 4. Publish to PyPI

```bash
pixi run -e release publish    # twine upload dist/*
```

- Username is `__token__`. At the prompt paste the token value (`pypi-...`), not its label
- "Not supported for trusted publishing" message is informational
- Irreversible. Confirm the tag and `dist/` match before running

## 5. After the upload

1. Verify in a clean environment: `pip install pysnt==X.Y.Z` then `pysnt.initialize()`
2. Create the GitHub release from the tag and attach the wheel and sdist from `dist/`.
   Publishing the release makes Zenodo mint a DOI, so do it only after PyPI succeeded
3. Start the next dev cycle if desired (`__version__ = "X.Y.(Z+1).dev0"`)

## Gotchas

- `ModuleNotFoundError: build`: use the `release` pixi environment, not `default`
- PyQt6 compiling from source for ages: the lock resolved an sdist because no wheel matched
  the assumed macOS. `[tool.pixi.system-requirements] macos = "14.0"` fixes it for pixi
  (this table is deprecated in newer pixi in favor of `platforms` entries, migrate later)
- `pixi lock` fails on sphinx/docutils: a conda package (e.g., twine) pinned docutils.
  Keep release-only tools in the `release` environment (no solve-group)
