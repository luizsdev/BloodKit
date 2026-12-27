// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "BloodKit",
    platforms: [.macOS(.v15)],
    products: [.library(name: "BloodKit", targets: ["BloodKit"])],
    targets: [
        .binaryTarget(name: "CBloodKit", path: "Vendor/CBloodKit.xcframework"),
        .target(name: "BloodKit", dependencies: ["CBloodKit"]),
        .testTarget(name: "BloodKitTests", dependencies: ["BloodKit"])
    ]
)
