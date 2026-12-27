![BloodKit — Small libraries. Measured performance.](assets/banner.svg)

[![SwiftPM 0.2.0](https://img.shields.io/badge/SwiftPM-0.2.0-F05138.svg)](https://github.com/luizsdev/BloodKit/releases/tag/v0.2.0)
[![npm 0.2.0](https://img.shields.io/badge/npm-0.2.0-CB3837.svg)](https://www.npmjs.com/package/bloodkit/v/0.2.0)
[![PyPI 0.2.0](https://img.shields.io/badge/PyPI-0.2.0-blue.svg)](https://pypi.org/project/bloodkit/0.2.0/)

**BloodKit** provides 46 native [Blood](https://blood-lang.org/) modules for images, audio, text, time series, tables and geometry. Use them from Swift, JavaScript, TypeScript, Python or C.

## Install BloodKit 0.2.0

All three prebuilt packages target **macOS 15+ on Apple Silicon** and include the native libraries. No Blood compiler is required.

| Runtime | Install | Examples |
| --- | --- | --- |
| Swift 6+ | `.package(url: "https://github.com/luizsdev/BloodKit.git", exact: "0.2.0")` | [SwiftPM and Xcode](#bloodkit-for-swiftpm) |
| Node.js 20+ | `npm install bloodkit` | [JavaScript](#javascript) · [TypeScript](#typescript) |
| Python 3.9+ | `python3 -m pip install bloodkit` | [Python](#python-39) |

In Xcode, paste `https://github.com/luizsdev/BloodKit.git` into **Add Package Dependencies**, choose **Exact Version** `0.2.0` and link **BloodKit**.

```swift
import BloodKit

let distance = try TextDistance.distance("kitten", "sitting") // 3
```

[All 46 modules](#native-packages) · [Swift API index](SWIFT.md) · [Build from source](#native-packages) · [C ABI](#use-the-c-abi) · [Benchmarks](#benchmarks) · [Gesture lab](#gesture-lab)

### Install from npm

```sh
npm install bloodkit
```

If you use Rosetta, check that `node -p "process.platform + ' ' + process.arch"` prints `darwin arm64`. For other targets, see [building from source](#native-packages).

### JavaScript

Save this CommonJS example as `example.cjs` and run `node example.cjs`.

```js
const distance = require('bloodkit/TextDistance');
const { LineIndex } = require('bloodkit');

console.log(distance('kitten', 'sitting')[0]); // 3n
console.log([...LineIndex(Buffer.from('one\ntwo'))]); // [0n, 4n]
```

`TextDistance` counts edits between Unicode code point sequences. `LineIndex` returns the starting byte offset of each line. Both return a `BigUint64Array`, so the values are JavaScript BigInts.

### TypeScript

The npm package includes declarations for the root and all 46 modules. For CommonJS, target ES2020 or newer.

```ts
import kit = require('bloodkit');
import distance = require('bloodkit/TextDistance');

const score: bigint = distance('kitten', 'sitting')[0];
const starts: BigUint64Array = kit.LineIndex(new Uint8Array([65, 10, 66]));
console.log(score, [...starts]); // 3n [0n, 2n]
```

In native Node ESM, use `import kit from 'bloodkit'` and call `kit.LineIndex(...)`, or import the explicit file with `import lines from 'bloodkit/LineIndex/index.js'`. Node ESM does not resolve the CommonJS directory shorthand.

To list all modules, run `node -p "Object.keys(require('bloodkit'))"`. Module names are case-sensitive.

### Python 3.9+

Install [BloodKit from PyPI](https://pypi.org/project/bloodkit/) with an arm64 Python interpreter on macOS 15+.
The wheel includes all 46 native libraries. No Blood compiler is needed.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install bloodkit
```

```python
from bloodkit.textdistance import distance
print(distance("kitten", "sitting"))  # 3
```

For any module, replace the Node example's local import with `require('bloodkit/PackageName')` or prefix the Python example's import with `bloodkit.`. For example, use `from bloodkit.grayplane import run`.

See the [Python build and release guide](PYPI.md) for source requirements and verification.

Verified on Apple Silicon with Swift 6.4.4, Node.js 26.15.1 and Python 3.15.3. Earlier compatible versions have not been tested.

## Native packages

Each package contains a Blood kernel, a build script that generates a C header, Python bindings and a synchronous Node-API addon. The instructions below cover building individual packages from source. The native kernels have no dependency on Swift or Apple frameworks.

[Images](#images-and-masks) · [Audio](#audio) · [Text](#text-and-bytes) · [Time series](#time-series) · [Tables](#tables-and-intervals) · [Geometry](#geometry)

### Node.js

Start with Blood 0.0.23, Python 3.9+, a C compiler, and Node.js 20+ with matching development headers. If headers are outside the Node installation, set NODE_INCLUDE to the directory containing node_api.h. No npm dependencies are required.

```sh
git clone https://github.com/luizsdev/BloodKit.git
cd BloodKit
npm run build -- TextDistance LineIndex
node packages/TextDistance/example.js  # TextDistance: kitten → sitting = 3n
```

```js
const distance = require('./packages/TextDistance');
const lines = require('./packages/LineIndex');

console.log(distance('kitten', 'sitting')[0]); // 3n
console.log([...lines(Buffer.from('one\ntwo'))]); // [0n, 4n]
```

Run `npm run build` to compile all 46 modules. You can also run `python3 tools/build_node.py LineIndex` directly. These are local builds for a repository checkout. No npm registry install is needed. Keep the shared library next to the addon in its build directory.

Use ordinary typed arrays of the exact type shown in each example. Buffer works for Uint8Array inputs. SharedArrayBuffer is unsupported. Scalar arguments take safe integer Numbers. Int64 and UInt64 outputs contain BigInt values. TextDistance also accepts strings and compares Unicode code points without normalization. Run large synchronous workloads outside your event loop.

If you see `Cannot find module './build/binding.node'` in a checkout, run `npm run build -- PackageName` from the repository root, substituting the directory name. A package's `./build.sh` alone generates the C library and header only.

#### Local TypeScript builds

In a checkout, use `import distance = require('./packages/TextDistance')` after building the addon.
The same runtime rules apply to TypeScript, including integer ranges and the restriction on shared buffers.

After changing a kernel signature, regenerate declarations with `python3 tools/node_types.py`.
With `tsc` on PATH, run `python3 tools/check_types.py dist/bloodkit-0.2.0.tgz` to compile and run the examples against the unpacked package. Omit the path to check the default archive produced by `tools/distribute.py`.

### Try one in Python

Install Blood 0.0.23 and Python 3.9+ first. Build from source on the machine that will run the library.

```sh
git clone https://github.com/luizsdev/BloodKit.git
cd BloodKit/packages/TextDistance
./build.sh
python3 example.py
python3 -c 'from textdistance import distance; print(distance("kitten", "sitting"))'
```

The last command prints **3**. Import the local module from its package directory after building. Python bindings copy inputs and outputs. For large buffers, measure conversion time or call the C ABI directly.

### Use the C ABI

Each build produces a shared library and a header in the package's build directory. Run the [LineIndex C example](packages/LineIndex/example.c) from the repository root with Blood and a C compiler.

```sh
cd packages/LineIndex
./build.sh
cc -std=c11 -Ibuild example.c -Lbuild -llineindex -Wl,-rpath,"$PWD/build" -o build/example
./build/example  # LineIndex C example passed
```

On each calling thread, check that blood_thread_enter() returns zero before invoking the kernel, then call blood_thread_leave() after a successful entry. When hosting multiple libraries, resolve runtime functions on the same library handle as the kernel. The Python modules do this for you.

### Compatibility and checks

Run `./check.sh` from the repository root with a C compiler, Python and Blood on PATH. It builds all 46 libraries, runs the Python examples in one process and links a LineIndex C client. Run `npm test` for those checks plus Node.js examples and boundary cases. Tested on Apple Silicon macOS with Blood 0.0.23 and Node.js 26.15.1. The scripts also have a Linux build path, currently unverified. Windows builds are not supported by these scripts.

#### Check distribution archives

On Apple Silicon with the Node build prerequisites, `python3 tools/distribute.py` builds both archives and writes checksums in `dist/`. The local build version comes from [tools/version.txt](tools/version.txt). The script uses npm pack and does not publish.

- `python3 tools/check_dist.py --extract` runs the Node and Python examples from unpacked local archives without installing anything. Use `--version 0.1.0` for older archives or `--dist PATH` for another directory.
- `python3 tools/check_dist.py` tests actual installs in a temporary npm project and Python virtual environment. The `--remote` option checks the older v0.1.2 GitHub archives. For 0.2.0 use npm and PyPI as shown above.

These experimental packages share the repository [MIT license](LICENSE). When redistributing compiled libraries, review the runtime license and third-party notices in your Blood installation. The measurements below cover separate Swift projects. Native package speedups have not been measured.

### Images and masks

| Package | Use it to |
| --- | --- |
| [PixelDiff](packages/PixelDiff) | Find the bounding box and pixel count of changes between two RGBA frames. |
| [AlphaCrop](packages/AlphaCrop) | Trim transparent borders from RGBA sprites. |
| [ColorBins](packages/ColorBins) | Count coarse RGB colors in an RGBA image while ignoring transparent pixels. |
| [AlphaBlend](packages/AlphaBlend) | Flatten RGBA onto a solid RGB background. |
| [GrayPlane](packages/GrayPlane) | Convert RGBA to luma for previews and analysis. |
| [EdgeMap](packages/EdgeMap) | Highlight horizontal and vertical contrast in grayscale rasters. |
| [IntegralPlane](packages/IntegralPlane) | Build summed-area tables for constant-time rectangle sums. |
| [MaskPack](packages/MaskPack) | Bit-pack a grayscale mask for compact storage. |
| [RotateTile](packages/RotateTile) | Rotate a grayscale raster clockwise by 90 degrees. |

### Audio

| Package | Use it to |
| --- | --- |
| [WaveGate](packages/WaveGate) | Find active spans in mono PCM16 audio using separate opening and closing levels. |
| [PeakView](packages/PeakView) | Downsample mono PCM16 into min/max pairs for waveform drawing. |
| [BlockPower](packages/BlockPower) | Measure mean squared PCM16 energy by block. |
| [ClipWatch](packages/ClipWatch) | Locate runs of clipped PCM16 samples. |
| [CrossFade](packages/CrossFade) | Blend two equal-length PCM16 clips with a linear ramp. |
| [MonoMix](packages/MonoMix) | Downmix interleaved PCM16 channels to mono. |
| [PeakScale](packages/PeakScale) | Normalize a mono PCM16 recording to a target peak. |
| [ZeroCross](packages/ZeroCross) | Locate polarity changes in signed audio. |

### Text and bytes

| Package | Use it to |
| --- | --- |
| [TextDistance](packages/TextDistance) | Compute Levenshtein distance between two Unicode code point sequences. |
| [LineIndex](packages/LineIndex) | Index byte offsets of line starts in logs and source files. |
| [ByteRuns](packages/ByteRuns) | Encode repeated bytes into count/value pairs for simple masks. |
| [ByteFind](packages/ByteFind) | Locate overlapping occurrences of a literal byte string. |
| [CsvRows](packages/CsvRows) | Index CSV records while respecting quoted newlines. |
| [LineFold](packages/LineFold) | Normalize CRLF and CR to LF without decoding text. |
| [TabAlign](packages/TabAlign) | Expand tabs to aligned spaces in ASCII source. |
| [UrlEscape](packages/UrlEscape) | Percent-encode raw bytes for a URL component. |
| [WordSpans](packages/WordSpans) | Index whitespace-delimited tokens without copying words. |

### Time series

| Package | Use it to |
| --- | --- |
| [RollingSum](packages/RollingSum) | Calculate sliding window totals over signed sensor readings. |
| [MedianThree](packages/MedianThree) | Remove isolated sensor spikes with a three-point median filter. |
| [StepDelta](packages/StepDelta) | Measure signed changes at a configurable lag. |
| [LocalPeaks](packages/LocalPeaks) | Find local maxima including flat peaks. |
| [BucketRank](packages/BucketRank) | Assign values to ordered histogram bins. |
| [GapFill](packages/GapFill) | Interpolate internal gaps in integer time series. |
| [Hysteresis](packages/Hysteresis) | Convert noisy sensor readings into a stable binary state. |

### Tables and intervals

| Package | Use it to |
| --- | --- |
| [RangeMerge](packages/RangeMerge) | Coalesce overlapping or adjacent intervals in sorted timelines. |
| [AsOfJoin](packages/AsOfJoin) | Match events to the latest earlier or simultaneous reference. |
| [FreeSlots](packages/FreeSlots) | Find unoccupied time inside a scheduling window. |
| [GroupTotals](packages/GroupTotals) | Sum values by sorted key in one pass. |
| [InverseOrder](packages/InverseOrder) | Invert a sort permutation to recover original row positions. |
| [SessionSplit](packages/SessionSplit) | Group events into sessions by inactivity. |
| [SetOverlap](packages/SetOverlap) | Intersect two sorted ID lists without duplicates. |

### Geometry

| Package | Use it to |
| --- | --- |
| [BoxClip](packages/BoxClip) | Clip bounding boxes to a viewport. |
| [GridSnap](packages/GridSnap) | Snap signed coordinates to the nearest grid line. |
| [LassoPick](packages/LassoPick) | Select points inside a freehand polygon. |
| [NearestPoint](packages/NearestPoint) | Find the closest point to a pointer location. |
| [PathClean](packages/PathClean) | Remove repeated vertices and redundant straight-line points. |
| [PolygonArea](packages/PolygonArea) | Measure signed polygon area without floating-point rounding. |

## Swift packages

### BloodKit for SwiftPM

BloodKit bundles all 46 modules in one static XCFramework for **Swift 6+, macOS 15+ and Apple Silicon**. No Blood compiler or separate runtime installation is required.

In Xcode, choose **File → Add Package Dependencies**, paste
`https://github.com/luizsdev/BloodKit.git`, select **Exact Version** `0.2.0`,
and add the **BloodKit** product to your app target.

For a SwiftPM project, add the dependency and target product in `Package.swift`:

```swift
// In the package's dependencies array
.package(url: "https://github.com/luizsdev/BloodKit.git", exact: "0.2.0")

// In the target's dependencies array
.product(name: "BloodKit", package: "BloodKit")
```

Use the same import for every module.

```swift
import BloodKit

let edits = try TextDistance.distance("kitten", "sitting")  // 3
let offsets = try LineIndex.starts("one\ntwo")             // [0, 4]
let peaks = try PeakView.peaks([-5, 9, 4, -1], block: 3)    // [-5, 9, -1, -1]
```

Run `swift run --package-path Examples/SwiftDemo -c release Demo` from this checkout.
See the [Swift integration guide and API index](SWIFT.md). The unified package starts at [v0.2.0](https://github.com/luizsdev/BloodKit/releases/tag/v0.2.0).

### Standalone Swift libraries

All three Swift packages ship with a compiled Blood kernel and a Swift implementation. You can use them without installing the Blood compiler.

| I want to… | Package | Default on Apple Silicon, macOS 15+ |
| --- | --- | --- |
| Search a command palette with typos and detect tied results | [FuzzyKit](https://github.com/luizsdev/FuzzyKit) | Blood with Swift fallback |
| Pick objects under a cursor or select a region on a canvas | [RectIndex](https://github.com/luizsdev/RectIndex) | Swift, with optional Blood |
| Find what changed in a window after a UI action | [WindowDelta](https://github.com/luizsdev/WindowDelta) | Blood SIMD with Swift fallback |

### RectIndex quick start

In Xcode, choose **File → Add Package Dependencies** and paste the URL of an individual repository. For example, add the following dependency to Package.swift and link the RectIndex product.

```swift
.package(url: "https://github.com/luizsdev/RectIndex.git", from: "0.1.0")
```

```swift
import RectIndex

let canvas = try RectIndex([Rect(0, 0, 120, 80), Rect(40, 20, 90, 60)])
let selection = try canvas.containing(x: 50, y: 30, backend: .automatic)
print(selection.ids.sorted()) // [0, 1]
print(selection.backend)      // The engine that handled the query
```

Each Swift library has its own repository and releases.

## Benchmarks

A faster kernel can still lose time crossing the language boundary. We compare complete queries, share the same index across engines, and check that results agree before timing.

| Workload on one M4 Pro | Swift | Blood | Data |
| --- | ---: | ---: | --- |
| Search 1M synthetic labels | 7.50 ms | **6.49 ms** | [FuzzyKit](https://github.com/luizsdev/FuzzyKit/blob/main/results.csv) |
| Pick a point among 1M rectangles | **0.513 µs** | 0.553 µs | [RectIndex](https://github.com/luizsdev/RectIndex/blob/main/results.csv) |
| Select a 512 × 512 area among 1M rectangles | 2.859 µs | **2.767 µs** | [RectIndex](https://github.com/luizsdev/RectIndex/blob/main/results.csv) |

Warm medians exclude index construction. RectIndex reports the median of 64-query batch averages. Its small area-query advantage reversed at p95. See the [WindowDelta comparison](https://github.com/luizsdev/WindowDelta/blob/main/BENCHMARK.md) for separate sparse, dense and temporal image workloads.

## Gesture lab

[StrutMotion](https://github.com/luizsdev/StrutMotion) replays synthetic trackpad gestures to measure latency and false activations. The faster policies introduced new false positives, so the default keeps early signals tentative. The simulator requires Blood 0.0.23. Physical trackpad validation is still open.

---

[MIT](LICENSE) · [Vector mark](assets/mark.svg) · [Banner](assets/banner.svg) · Built by [luizsdev](https://github.com/luizsdev)
