# BloodKit for Swift

BloodKit supports macOS 15+ on Apple Silicon with Swift 6 or newer. The static
XCFramework is included in the Git tag. No Blood compiler is required.

In Xcode, add `https://github.com/luizsdev/BloodKit.git` under **File → Add Package Dependencies**,
choose **Exact Version** `0.2.0`, then link the **BloodKit** product.

For a SwiftPM executable with a `Sources/Demo/main.swift` file, use this manifest:

```swift
// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "SwiftDemo",
    platforms: [.macOS(.v15)],
    dependencies: [
        .package(url: "https://github.com/luizsdev/BloodKit.git", exact: "0.2.0")
    ],
    targets: [
        .executableTarget(name: "Demo", dependencies: [
            .product(name: "BloodKit", package: "BloodKit")
        ])
    ]
)
```

For local development with a sibling checkout, replace the URL dependency with
`.package(name: "BloodKit", path: "../BloodKit")`.

The [demo manifest](Examples/SwiftDemo/Package.swift) and [executable](Examples/SwiftDemo/Sources/Demo/main.swift)
form a separate consumer package. From the repository root, run

```sh
swift run --package-path Examples/SwiftDemo -c release Demo
```

## Calling kernels

```swift
import BloodKit

do {
    let distance = try TextDistance.distance("kitten", "sitting")
    let offsets = try LineIndex.starts("é\nabc")
    print(distance, offsets) // 3 [0, 3]
} catch {
    print(error)
}
```

All calls are synchronous and throwing. The Swift layer manages thread registration,
output storage and native status codes. Handle `BloodKitError.invalidInput(module:)`
for rejected parameters. Large inputs can block the calling thread. Use a background
task for expensive processing. TextDistance compares Unicode scalars without
normalizing, and LineIndex measures UTF-8 bytes. Intervals use flat start/end pairs
with an exclusive end. See the source links for parameter types and output layouts.

## API index

### Text and bytes

| Swift API | Result |
| --- | --- |
| [`LineIndex.starts(String)`](Sources/BloodKit/Text.swift) | `[UInt64]` |
| [`LineIndex.starts([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt64]` |
| [`ByteRuns.encode([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt8]` |
| [`ByteFind.offsets([UInt8], needle: [UInt8])`](Sources/BloodKit/Text.swift) | `[UInt64]` |
| [`CsvRows.starts([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt64]` |
| [`LineFold.normalize([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt8]` |
| [`TabAlign.expand([UInt8], width: Int)`](Sources/BloodKit/Text.swift) | `[UInt8]` |
| [`UrlEscape.encode([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt8]` |
| [`WordSpans.spans([UInt8])`](Sources/BloodKit/Text.swift) | `[UInt64]` |
| [`TextDistance.distance(String, String)`](Sources/BloodKit/TextDistance.swift) | `UInt64` |
| [`TextDistance.distance([UInt32], [UInt32])`](Sources/BloodKit/TextDistance.swift) | `UInt64` |

### Images and masks

| Swift API | Result |
| --- | --- |
| [`PixelDiff.changes([UInt8], after: [UInt8], width: Int, threshold: UInt8)`](Sources/BloodKit/Images.swift) | `[UInt64]` |
| [`AlphaCrop.bounds([UInt8], width: Int, threshold: UInt8)`](Sources/BloodKit/Images.swift) | `[UInt64]` |
| [`ColorBins.histogram([UInt8])`](Sources/BloodKit/Images.swift) | `[UInt64]` |
| [`AlphaBlend.blend([UInt8], background: [UInt8])`](Sources/BloodKit/Images.swift) | `[UInt8]` |
| [`GrayPlane.grayscale([UInt8])`](Sources/BloodKit/Images.swift) | `[UInt8]` |
| [`EdgeMap.edges([UInt8], width: Int)`](Sources/BloodKit/Images.swift) | `[UInt8]` |
| [`IntegralPlane.sums([UInt8], width: Int)`](Sources/BloodKit/Images.swift) | `[UInt64]` |
| [`MaskPack.pack([UInt8], threshold: Int)`](Sources/BloodKit/Images.swift) | `[UInt8]` |
| [`RotateTile.clockwise([UInt8], width: Int)`](Sources/BloodKit/Images.swift) | `[UInt8]` |

### Audio

| Swift API | Result |
| --- | --- |
| [`WaveGate.spans([Int16], high: Int32, low: Int32)`](Sources/BloodKit/Audio.swift) | `[UInt64]` |
| [`PeakView.peaks([Int16], block: Int)`](Sources/BloodKit/Audio.swift) | `[Int16]` |
| [`BlockPower.power([Int16], block: Int)`](Sources/BloodKit/Audio.swift) | `[UInt64]` |
| [`ClipWatch.spans([Int16], threshold: Int)`](Sources/BloodKit/Audio.swift) | `[UInt64]` |
| [`CrossFade.blend([Int16], second: [Int16])`](Sources/BloodKit/Audio.swift) | `[Int16]` |
| [`MonoMix.mix([Int16], channels: Int)`](Sources/BloodKit/Audio.swift) | `[Int16]` |
| [`PeakScale.normalize([Int16], peak: Int)`](Sources/BloodKit/Audio.swift) | `[Int16]` |
| [`ZeroCross.indices([Int16])`](Sources/BloodKit/Audio.swift) | `[UInt64]` |

### Time series

| Swift API | Result |
| --- | --- |
| [`RollingSum.totals([Int32], window: Int)`](Sources/BloodKit/TimeSeries.swift) | `[Int64]` |
| [`MedianThree.filter([Int32])`](Sources/BloodKit/TimeSeries.swift) | `[Int32]` |
| [`StepDelta.differences([Int32], lag: Int)`](Sources/BloodKit/TimeSeries.swift) | `[Int64]` |
| [`LocalPeaks.indices([Int32])`](Sources/BloodKit/TimeSeries.swift) | `[UInt64]` |
| [`BucketRank.ranks([Int32], thresholds: [Int32])`](Sources/BloodKit/TimeSeries.swift) | `[UInt64]` |
| [`GapFill.interpolate([Int32])`](Sources/BloodKit/TimeSeries.swift) | `[Int32]` |
| [`Hysteresis.states([Int32], thresholds: [Int32])`](Sources/BloodKit/TimeSeries.swift) | `[UInt8]` |

### Tables and intervals

| Swift API | Result |
| --- | --- |
| [`RangeMerge.merge([Int32])`](Sources/BloodKit/Tables.swift) | `[Int32]` |
| [`AsOfJoin.indices([Int32], references: [Int32])`](Sources/BloodKit/Tables.swift) | `[Int64]` |
| [`FreeSlots.gaps([Int32], window: [Int32])`](Sources/BloodKit/Tables.swift) | `[Int32]` |
| [`GroupTotals.totals([Int32], values: [Int32])`](Sources/BloodKit/Tables.swift) | `[Int64]` |
| [`InverseOrder.invert([Int32])`](Sources/BloodKit/Tables.swift) | `[Int32]` |
| [`SessionSplit.spans([Int32], maxGap: Int)`](Sources/BloodKit/Tables.swift) | `[UInt64]` |
| [`SetOverlap.intersection([Int32], second: [Int32])`](Sources/BloodKit/Tables.swift) | `[Int32]` |

### Geometry

| Swift API | Result |
| --- | --- |
| [`BoxClip.clip([Int32], viewport: [Int32])`](Sources/BloodKit/Geometry.swift) | `[Int32]` |
| [`GridSnap.snap([Int32], spacing: Int)`](Sources/BloodKit/Geometry.swift) | `[Int64]` |
| [`LassoPick.mask([Int16], polygon: [Int16])`](Sources/BloodKit/Geometry.swift) | `[UInt8]` |
| [`NearestPoint.nearest([Int16], target: [Int16])`](Sources/BloodKit/Geometry.swift) | `[UInt64]` |
| [`PathClean.simplify([Int16])`](Sources/BloodKit/Geometry.swift) | `[Int16]` |
| [`PolygonArea.twiceSignedArea([Int16])`](Sources/BloodKit/Geometry.swift) | `Int64` |

## Maintainers

Run `swift test` with a Swift 6 toolchain that includes XCTest. The module tests
use the same input and output vectors as the JavaScript examples.

Only maintainers rebuilding the native archive need Blood 0.0.23.
Run `python3 tools/build_swift.py` on an Apple Silicon Mac after changing kernels.
The script combines the 46 sources into one static library with a private runtime
prefix, then creates the local XCFramework and copies the [runtime notices](Vendor/Blood).
Review the generated header and Swift signatures together when changing the ABI.
Keep the XCFramework, [MIT license](LICENSE) and runtime notices with the package.
