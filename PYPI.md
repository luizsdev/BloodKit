# BloodKit on PyPI

The intended project name on production PyPI is `bloodkit`.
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

## First release from GitHub

1. Confirm the project name and authorized owner on PyPI. A missing public listing
   does not reserve the name. A verified account with 2FA still needs upload authorization.
2. For [Trusted Publishing](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/),
   the planned pending publisher is PyPI project `bloodkit`, GitHub owner `luizsdev`,
   repository `BloodKit`, workflow filename `publish-pypi.yml`, environment `pypi`.
   These are proposed settings. This preparation does not create a publisher or workflow.
3. After approval, use a protected GitHub environment and manual release approval.
   Build on a compatible arm64 Mac with Blood, or supply the reviewed artifacts
   from that machine. Verify their hashes against the approved values. Give only
   the publishing job `id-token: write`. Use a Linux publishing job with the
   [PyPI publishing action](https://github.com/pypa/gh-action-pypi-publish)
   and restrict its input directory to the approved wheel and sdist.
4. Verify both SHA-256 hashes at the [version endpoint](https://pypi.org/pypi/bloodkit/0.1.2/json),
   check the rendered README, then test the public install in a clean environment.
   Update the GitHub quick start and badge after the public package is available.

```sh
python3 -m pip install --only-binary=:all: bloodkit
python3 -c 'from bloodkit.textdistance import distance; print(distance("kitten", "sitting"))'
```

The example prints `3`. Keep the GitHub release link for users who need the older build.
