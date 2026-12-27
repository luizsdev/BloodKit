internal import CBloodKit

/// Index byte offsets of line starts in logs and source files.
public enum LineIndex {
    /// Returns UTF-8 byte offsets, not Swift character indices.
    public static func starts(_ text: String) throws -> [UInt64] {
        try starts(Array(text.utf8))
    }

    /// Recognizes LF, CR and CRLF. Always includes offset zero. A trailing newline creates a final empty line.
    public static func starts(_ bytes: [UInt8]) throws -> [UInt64] {
        return try runKernel("LineIndex", capacity: bytes.count + 1) { out, size in
            bk_lineindex(bytes.storageForC, bytes.count, out, size)
        }
    }
}

/// Encode repeated bytes into count/value pairs for simple masks.
public enum ByteRuns {
    /// Each run occupies two bytes, count first. Runs longer than 255 split at that limit.
    public static func encode(_ bytes: [UInt8]) throws -> [UInt8] {
        return try runKernel("ByteRuns", capacity: 2 * bytes.count) { out, size in
            bk_byteruns(bytes.storageForC, bytes.count, out, size)
        }
    }
}

/// Locate overlapping occurrences of a literal byte string.
public enum ByteFind {
    /// Second input is a nonempty needle. Returns start offsets. Direct comparison is best for short needles.
    public static func offsets(_ bytes: [UInt8], needle: [UInt8]) throws -> [UInt64] {
        return try runKernel("ByteFind", capacity: bytes.count) { out, size in
            bk_bytefind(bytes.storageForC, bytes.count, needle.storageForC, needle.count, out, size)
        }
    }
}

/// Index CSV records while respecting quoted newlines.
public enum CsvRows {
    /// Returns offsets of non-phantom row starts for LF or CRLF CSV. Quoted fields support doubled quotes. Rejects unbalanced quotes. Assumes otherwise well-formed input.
    public static func starts(_ bytes: [UInt8]) throws -> [UInt64] {
        return try runKernel("CsvRows", capacity: bytes.count) { out, size in
            bk_csvrows(bytes.storageForC, bytes.count, out, size)
        }
    }
}

/// Normalize CRLF and CR to LF without decoding text.
public enum LineFold {
    /// Works on ASCII-compatible byte encodings. All other bytes pass through.
    public static func normalize(_ bytes: [UInt8]) throws -> [UInt8] {
        return try runKernel("LineFold", capacity: bytes.count) { out, size in
            bk_linefold(bytes.storageForC, bytes.count, out, size)
        }
    }
}

/// Expand tabs to aligned spaces in ASCII source.
public enum TabAlign {
    /// Tab width must be between 1 and 16. Columns reset at CR and LF. Counts bytes rather than Unicode display width.
    public static func expand(_ bytes: [UInt8], width: Int) throws -> [UInt8] {
        guard (1...16).contains(width) else { throw BloodKitError.invalidInput(module: "TabAlign") }
        return try runKernel("TabAlign", capacity: 16 * bytes.count) { out, size in
            bk_tabalign(bytes.storageForC, bytes.count, UInt64(width), out, size)
        }
    }
}

/// Percent-encode raw bytes for a URL component.
public enum UrlEscape {
    /// Leaves RFC 3986 unreserved characters unchanged. Spaces become %20. Output is ASCII.
    public static func encode(_ bytes: [UInt8]) throws -> [UInt8] {
        return try runKernel("UrlEscape", capacity: 3 * bytes.count) { out, size in
            bk_urlescape(bytes.storageForC, bytes.count, out, size)
        }
    }
}

/// Index whitespace-delimited tokens without copying words.
public enum WordSpans {
    /// ASCII whitespace separates tokens. Returns half-open byte offset pairs.
    public static func spans(_ bytes: [UInt8]) throws -> [UInt64] {
        return try runKernel("WordSpans", capacity: bytes.count + 1) { out, size in
            bk_wordspans(bytes.storageForC, bytes.count, out, size)
        }
    }
}
