internal import CBloodKit

/// Calculate sliding window totals over signed sensor readings.
public enum RollingSum {
    /// Pass Int32 samples and a positive window up to 2^31−1. Only complete windows produce output.
    public static func totals(_ values: [Int32], window: Int) throws -> [Int64] {
        guard window > 0 else { throw BloodKitError.invalidInput(module: "RollingSum") }
        return try runKernel("RollingSum", capacity: values.count) { out, size in
            bk_rollingsum(values.storageForC, values.count, UInt64(window), out, size)
        }
    }
}

/// Remove isolated sensor spikes with a three-point median filter.
public enum MedianThree {
    /// Keeps endpoints unchanged.
    public static func filter(_ values: [Int32]) throws -> [Int32] {
        return try runKernel("MedianThree", capacity: values.count) { out, size in
            bk_medianthree(values.storageForC, values.count, out, size)
        }
    }
}

/// Measure signed changes at a configurable lag.
public enum StepDelta {
    /// The lag must be positive. Returns 64-bit differences without Int32 overflow.
    public static func differences(_ values: [Int32], lag: Int) throws -> [Int64] {
        guard lag > 0 else { throw BloodKitError.invalidInput(module: "StepDelta") }
        return try runKernel("StepDelta", capacity: values.count) { out, size in
            bk_stepdelta(values.storageForC, values.count, UInt64(lag), out, size)
        }
    }
}

/// Find local maxima including flat peaks.
public enum LocalPeaks {
    /// A flat peak returns its lower midpoint. Endpoints are excluded. Output contains indices.
    public static func indices(_ values: [Int32]) throws -> [UInt64] {
        return try runKernel("LocalPeaks", capacity: values.count) { out, size in
            bk_localpeaks(values.storageForC, values.count, out, size)
        }
    }
}

/// Assign values to ordered histogram bins.
public enum BucketRank {
    /// Second array holds strictly increasing thresholds. Returns the count of thresholds less than or equal to each value via binary search.
    public static func ranks(_ values: [Int32], thresholds: [Int32]) throws -> [UInt64] {
        return try runKernel("BucketRank", capacity: values.count) { out, size in
            bk_bucketrank(values.storageForC, values.count, thresholds.storageForC, thresholds.count, out, size)
        }
    }
}

/// Interpolate internal gaps in integer time series.
public enum GapFill {
    /// The Int32 minimum marks missing data. Leading and trailing gaps stay missing. Linear increments truncate toward zero.
    public static func interpolate(_ values: [Int32]) throws -> [Int32] {
        return try runKernel("GapFill", capacity: values.count) { out, size in
            bk_gapfill(values.storageForC, values.count, out, size)
        }
    }
}

/// Convert noisy sensor readings into a stable binary state.
public enum Hysteresis {
    /// Second array is [low, high] with low below high. Initially off. Switch on at high and off at low.
    public static func states(_ values: [Int32], thresholds: [Int32]) throws -> [UInt8] {
        return try runKernel("Hysteresis", capacity: values.count) { out, size in
            bk_hysteresis(values.storageForC, values.count, thresholds.storageForC, thresholds.count, out, size)
        }
    }
}
