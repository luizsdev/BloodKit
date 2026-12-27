![BloodKit — Small libraries. Measured performance.](assets/banner.svg)

**BloodKit** brings small [Blood](https://blood-lang.org/) libraries to Python, C and Swift. Crop a sprite, draw a waveform or compare a million search candidates. Each package solves one problem and provides usage examples.

[10 native packages](#native-packages) · [3 Swift packages](#swift-packages) · [Benchmarks](#benchmarks) · [Gesture lab](#gesture-lab)

## Native packages

Each folder is an independent package (version 0.1.0) written in Blood with a C ABI and a local Python binding using only the standard library. No Swift or Apple frameworks are required by these kernels.

| Package | Use it to |
| --- | --- |
| [PixelDiff](packages/PixelDiff) | Find the bounding box and pixel count of changes between two RGBA frames. |
| [AlphaCrop](packages/AlphaCrop) | Trim transparent borders from RGBA sprites. |
| [WaveGate](packages/WaveGate) | Find active spans in mono PCM16 audio using separate opening and closing levels. |
| [PeakView](packages/PeakView) | Downsample mono PCM16 into min/max pairs for waveform drawing. |
| [TextDistance](packages/TextDistance) | Compute Levenshtein distance between two Unicode code point sequences. |
| [LineIndex](packages/LineIndex) | Index byte offsets of line starts in logs and source files. |
| [RangeMerge](packages/RangeMerge) | Coalesce overlapping or adjacent intervals in sorted timelines. |
| [ByteRuns](packages/ByteRuns) | Encode repeated bytes into count/value pairs for simple masks. |
| [RollingSum](packages/RollingSum) | Calculate sliding window totals over signed sensor readings. |
| [ColorBins](packages/ColorBins) | Count coarse RGB colors in an RGBA image while ignoring transparent pixels. |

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

Each build produces a shared library and a header in the package's build directory. Follow the [LineIndex C example](packages/LineIndex/example.c). On each calling thread, check that blood_thread_enter() returns zero before invoking the kernel, then call blood_thread_leave() after a successful entry. When hosting multiple libraries, resolve runtime functions on the same library handle as the kernel. The Python modules do this for you.

### Compatibility and checks

Run `./check.sh` from the repository root with a C compiler, Python and Blood on PATH. It builds all ten libraries, runs the Python examples in one process and links a C client. Tested on Apple Silicon macOS with Blood 0.0.23. The scripts also have a Linux build path, currently unverified. No Windows build script or prebuilt native packages are included.

These experimental packages share the repository [MIT license](LICENSE). When redistributing compiled libraries, review the runtime license and third-party notices in your Blood installation. The measurements below cover separate Swift projects. Native package speedups have not been measured.

## Swift packages

All three Swift packages ship with a compiled Blood kernel and a Swift implementation. You can use them without installing the Blood compiler.

| I want to… | Package | Default on Apple Silicon, macOS 15+ |
| --- | --- | --- |
| Search a command palette with typos and detect tied results | [FuzzyKit](https://github.com/luizsdev/FuzzyKit) | Blood with Swift fallback |
| Pick objects under a cursor or select a region on a canvas | [RectIndex](https://github.com/luizsdev/RectIndex) | Swift, with optional Blood |
| Find what changed in a window after a UI action | [WindowDelta](https://github.com/luizsdev/WindowDelta) | Blood SIMD with Swift fallback |

### Swift quick start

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
