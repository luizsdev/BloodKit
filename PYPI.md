# BloodKit on PyPI

[BloodKit 0.1.2](https://pypi.org/project/bloodkit/0.1.2/) is available on PyPI.
The PyPI description comes from [tools/pypi-README.md](tools/pypi-README.md).
The Python build uses the version in [tools/version.txt](tools/version.txt).
The Python backend uses the standard library and builds from the 46 Blood sources.

## Build and review

Use an arm64 Python interpreter on macOS 15+ with Blood 0.0.23, Apple developer
tools, and the matching Blood license files under `$BLOOD_HOME/default`
(default `~/.blood/default`). The following commands use locally available uv
and pip. The check creates a temporary virtual environment without installing pip
into it and uses the host pip's `--python` option.

```sh
uv build --offline --no-python-downloads --no-build-isolation --python "$(command -v python3)" --out-dir dist/pypi
python3 tools/check_pypi.py
```

The wheel targets macOS 15+ arm64 only. The source archive requires Blood
and targets the same platform. Review the archives, licenses and hashes before
upload. Keep npm, older wheels and checksum files out of the upload.

## Publication and verification

The [manual workflow](.github/workflows/publish-pypi.yml) runs on `main` with
the protected `pypi` environment and review by `luizsdev`. The publishing job
uses `contents: read` and `id-token: write` with PyPI Trusted Publishing.

The [0.1.2 run](https://github.com/luizsdev/BloodKit/actions/runs/52066988338)
verified both prepared files against the SHA-256 values pinned in the workflow.
The Git blobs are temporary transfer objects. Use the [PyPI files](https://pypi.org/project/bloodkit/0.1.2/#files)
for downloads and compare their digests with the [release metadata](https://pypi.org/pypi/bloodkit/0.1.2/json).
For future versions, review new artifacts and update both object IDs, filenames
and SHA-256 values before dispatching the workflow.

To verify this release in a clean environment on a supported Mac, run

```sh
python3 -m pip install --no-cache-dir --only-binary=:all: bloodkit==0.1.2
python3 -c 'from bloodkit.textdistance import distance; print(distance("kitten", "sitting"))'
```

The example prints `3`.
