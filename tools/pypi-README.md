# BloodKit

46 native modules for images, audio, text, time series, tables and geometry.
Each module exposes a synchronous Python function backed by a compiled Blood kernel.

## Install

Use **Python 3.9+ running as arm64 on Apple Silicon, macOS 15 or later**.
The wheel includes the native libraries. No Blood compiler or third-party Python
dependencies are needed to use it.

```sh
python3 -m pip install --only-binary=:all: bloodkit
```

Check the interpreter with `python3 -c "import platform; print(platform.system(), platform.machine())"`.
It should print `Darwin arm64`. Intel Macs, Rosetta, Windows and Linux are outside this release's build targets.

## Examples

```python
from bloodkit.textdistance import distance
from bloodkit.lineindex import starts
from bloodkit.grayplane import run as grayscale

assert distance("kitten", "sitting") == 3
assert starts(b"one\ntwo") == [0, 4]
assert grayscale([255, 0, 0, 255, 0, 255, 0, 255]) == [77, 149]
```

`distance` compares Unicode code points without normalization. Line offsets count
bytes. Python bindings copy inputs and outputs. Bound the length of strings passed
to edit distance, which takes quadratic time for equal lengths.

See the [module directory](https://github.com/luizsdev/BloodKit#native-packages).
Prefix local Python imports in those examples with `bloodkit.`.

## Building from source

The source distribution targets the same platform and requires Blood 0.0.23
on PATH, the matching runtime notices in `$BLOOD_HOME/default` (default
`~/.blood/default`), and Apple developer tools including `lipo` and `otool`.
Building from source compiles all 46 libraries. Node.js is not required.

[MIT license](https://github.com/luizsdev/BloodKit/blob/main/LICENSE) ·
[Report issues](https://github.com/luizsdev/BloodKit/issues)
