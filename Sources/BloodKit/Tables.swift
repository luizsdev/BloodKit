internal import CBloodKit

/// Coalesce overlapping or adjacent intervals in sorted timelines.
public enum RangeMerge {
    /// Supply flat Int32 start/end pairs sorted by start. Each span is half-open. Empty spans are skipped and inverted or unsorted inputs are rejected.
    public static func merge(_ pairs: [Int32]) throws -> [Int32] {
        return try runKernel("RangeMerge", capacity: pairs.count) { out, size in
            bk_rangemerge(pairs.storageForC, pairs.count, out, size)
        }
    }
}

/// Match events to the latest earlier or simultaneous reference.
public enum AsOfJoin {
    /// Both arrays contain nondecreasing timestamps in the same units. Returns zero-based positions in the second array or -1 before the first reference. Ties use the last position.
    public static func indices(_ timestamps: [Int32], references: [Int32]) throws -> [Int64] {
        return try runKernel("AsOfJoin", capacity: timestamps.count) { out, size in
            bk_asofjoin(timestamps.storageForC, timestamps.count, references.storageForC, references.count, out, size)
        }
    }
}

/// Find unoccupied time inside a scheduling window.
public enum FreeSlots {
    /// Sorted start/end pairs may overlap. Second array is the half-open search window [start, end]. Returns flat pairs clipped to the window.
    public static func gaps(_ busy: [Int32], window: [Int32]) throws -> [Int32] {
        return try runKernel("FreeSlots", capacity: busy.count + 2) { out, size in
            bk_freeslots(busy.storageForC, busy.count, window.storageForC, window.count, out, size)
        }
    }
}

/// Sum values by sorted key in one pass.
public enum GroupTotals {
    /// Keys are nondecreasing Int32 IDs. Second array supplies one signed value per key. Returns flat Int64 key/sum pairs.
    public static func totals(_ keys: [Int32], values: [Int32]) throws -> [Int64] {
        return try runKernel("GroupTotals", capacity: 2 * keys.count) { out, size in
            bk_grouptotals(keys.storageForC, keys.count, values.storageForC, values.count, out, size)
        }
    }
}

/// Invert a sort permutation to recover original row positions.
public enum InverseOrder {
    /// Requires a permutation of indices from zero to N minus one. Invalid or duplicate entries fail.
    public static func invert(_ permutation: [Int32]) throws -> [Int32] {
        return try runKernel("InverseOrder", capacity: permutation.count) { out, size in
            bk_inverseorder(permutation.storageForC, permutation.count, out, size)
        }
    }
}

/// Group events into sessions by inactivity.
public enum SessionSplit {
    /// Input timestamps must be nondecreasing. MaxGap is the largest gap within a session. Returns half-open index pairs.
    public static func spans(_ timestamps: [Int32], maxGap: Int) throws -> [UInt64] {
        guard maxGap >= 0 else { throw BloodKitError.invalidInput(module: "SessionSplit") }
        return try runKernel("SessionSplit", capacity: 2 * timestamps.count) { out, size in
            bk_sessionsplit(timestamps.storageForC, timestamps.count, UInt64(maxGap), out, size)
        }
    }
}

/// Intersect two sorted ID lists without duplicates.
public enum SetOverlap {
    /// Both arrays must be nondecreasing. Returns distinct common IDs.
    public static func intersection(_ first: [Int32], second: [Int32]) throws -> [Int32] {
        return try runKernel("SetOverlap", capacity: first.count) { out, size in
            bk_setoverlap(first.storageForC, first.count, second.storageForC, second.count, out, size)
        }
    }
}
