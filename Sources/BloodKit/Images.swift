internal import CBloodKit

/// Find the bounding box and pixel count of changes between two RGBA frames.
public enum PixelDiff {
    /// Pass tightly packed RGBA8 bytes of equal size, positive width and an inclusive threshold from 1 to 255. Any channel including alpha can trigger a hit.
    public static func changes(_ before: [UInt8], after: [UInt8], width: Int, threshold: UInt8) throws -> [UInt64] {
        guard width > 0 else { throw BloodKitError.invalidInput(module: "PixelDiff") }
        return try runKernel("PixelDiff", capacity: 5) { out, size in
            bk_pixeldiff(before.storageForC, before.count, after.storageForC, after.count, UInt64(width), threshold, out, size)
        }
    }
}

/// Trim transparent borders from RGBA sprites.
public enum AlphaCrop {
    /// Input is packed RGBA8 with a positive row width. Pixels at or above the alpha threshold (1–255) are kept.
    public static func bounds(_ rgba: [UInt8], width: Int, threshold: UInt8) throws -> [UInt64] {
        guard width > 0 else { throw BloodKitError.invalidInput(module: "AlphaCrop") }
        return try runKernel("AlphaCrop", capacity: 4) { out, size in
            bk_alphacrop(rgba.storageForC, rgba.count, UInt64(width), threshold, out, size)
        }
    }
}

/// Count coarse RGB colors in an RGBA image while ignoring transparent pixels.
public enum ColorBins {
    /// Each channel uses its top three bits.
    public static func histogram(_ rgba: [UInt8]) throws -> [UInt64] {
        return try runKernel("ColorBins", capacity: 512) { out, size in
            bk_colorbins(rgba.storageForC, rgba.count, out, size)
        }
    }
}

/// Flatten RGBA onto a solid RGB background.
public enum AlphaBlend {
    /// Straight RGBA8 over three background bytes, rounded to nearest in encoded space. Returns packed RGB.
    public static func blend(_ rgba: [UInt8], background: [UInt8]) throws -> [UInt8] {
        return try runKernel("AlphaBlend", capacity: rgba.count / 4 * 3) { out, size in
            bk_alphablend(rgba.storageForC, rgba.count, background.storageForC, background.count, out, size)
        }
    }
}

/// Convert RGBA to luma for previews and analysis.
public enum GrayPlane {
    /// Packed RGBA8, alpha ignored. Integer Rec. 601 approximation.
    public static func grayscale(_ rgba: [UInt8]) throws -> [UInt8] {
        return try runKernel("GrayPlane", capacity: rgba.count / 4) { out, size in
            bk_grayplane(rgba.storageForC, rgba.count, out, size)
        }
    }
}

/// Highlight horizontal and vertical contrast in grayscale rasters.
public enum EdgeMap {
    /// Output is the larger absolute difference against the left and upper neighbors. Missing neighbors contribute zero.
    public static func edges(_ pixels: [UInt8], width: Int) throws -> [UInt8] {
        guard width > 0 else { throw BloodKitError.invalidInput(module: "EdgeMap") }
        return try runKernel("EdgeMap", capacity: pixels.count) { out, size in
            bk_edgemap(pixels.storageForC, pixels.count, UInt64(width), out, size)
        }
    }
}

/// Build summed-area tables for constant-time rectangle sums.
public enum IntegralPlane {
    /// Each cell sums all grayscale samples above and left including itself. No padding.
    public static func sums(_ pixels: [UInt8], width: Int) throws -> [UInt64] {
        guard width > 0 else { throw BloodKitError.invalidInput(module: "IntegralPlane") }
        return try runKernel("IntegralPlane", capacity: pixels.count) { out, size in
            bk_integralplane(pixels.storageForC, pixels.count, UInt64(width), out, size)
        }
    }
}

/// Bit-pack a grayscale mask for compact storage.
public enum MaskPack {
    /// Uses an inclusive threshold from 0 to 255. Most significant bit first with zero padding.
    public static func pack(_ pixels: [UInt8], threshold: Int) throws -> [UInt8] {
        guard (0...255).contains(threshold) else { throw BloodKitError.invalidInput(module: "MaskPack") }
        return try runKernel("MaskPack", capacity: (pixels.count + 7) / 8) { out, size in
            bk_maskpack(pixels.storageForC, pixels.count, UInt64(threshold), out, size)
        }
    }
}

/// Rotate a grayscale raster clockwise by 90 degrees.
public enum RotateTile {
    /// Width is the positive source width in pixels. Output width is the original height.
    public static func clockwise(_ pixels: [UInt8], width: Int) throws -> [UInt8] {
        guard width > 0 else { throw BloodKitError.invalidInput(module: "RotateTile") }
        return try runKernel("RotateTile", capacity: pixels.count) { out, size in
            bk_rotatetile(pixels.storageForC, pixels.count, UInt64(width), out, size)
        }
    }
}
