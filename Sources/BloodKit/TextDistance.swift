internal import CBloodKit

/// Levenshtein distance over Unicode scalar values, without normalization.
public enum TextDistance {
    public static func distance(_ a: String, _ b: String) throws -> UInt64 {
        try distance(a.unicodeScalars.map(\.value), b.unicodeScalars.map(\.value))
    }

    /// Compares arbitrary UInt32 sequences using one row of scratch storage.
    public static func distance(_ a: [UInt32], _ b: [UInt32]) throws -> UInt64 {
        let (lhs, rhs) = a.count >= b.count ? (a, b) : (b, a)
        let row: [UInt64] = try runKernel("TextDistance", capacity: rhs.count + 1) { out, size in
            bk_textdistance(lhs.storageForC, lhs.count, rhs.storageForC, rhs.count, out, size)
        }
        guard let value = row.first else { throw BloodKitError.invalidResult(module: "TextDistance") }
        return value
    }
}
