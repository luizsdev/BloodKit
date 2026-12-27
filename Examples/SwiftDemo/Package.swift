// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "SwiftDemo",
    platforms: [.macOS(.v15)],
    dependencies: [.package(name: "BloodKit", path: "../..")],
    targets: [
        .executableTarget(name: "Demo", dependencies: [
            .product(name: "BloodKit", package: "BloodKit")
        ])
    ]
)
