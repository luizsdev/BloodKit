![BloodKit — Small libraries. Measured performance.](assets/banner.svg)

**BloodKit** is a collection of independent macOS libraries exploring where [Blood](https://blood-lang.org/) can speed up Swift apps. Pick one package, run its benchmarks, and see what changes on your hardware.

[Packages](#packages) · [Quick start](#quick-start) · [Benchmarks](#benchmarks) · [Gesture lab](#gesture-lab)

## Packages

All three Swift packages ship with a compiled Blood kernel and a Swift implementation. You can use them without installing the Blood compiler.

| I want to… | Package | Default on Apple Silicon, macOS 15+ |
| --- | --- | --- |
| Search a command palette with typos and detect tied results | [FuzzyKit](https://github.com/luizsdev/FuzzyKit) | Blood with Swift fallback |
| Pick objects under a cursor or select a region on a canvas | [RectIndex](https://github.com/luizsdev/RectIndex) | Swift, with optional Blood |
| Find what changed in a window after a UI action | [WindowDelta](https://github.com/luizsdev/WindowDelta) | Blood SIMD with Swift fallback |

## Quick start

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

Each library has its own releases. This repository is the directory.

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
