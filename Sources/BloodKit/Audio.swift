internal import CBloodKit

/// Find active spans in mono PCM16 audio using separate opening and closing levels.
public enum WaveGate {
    /// Set open level from 1 to 32768 and close level from 0 to open level. A sample at or above the open level starts a span. A magnitude at or below the close level ends it unless it also reaches the open level. Output is a flat sequence of half-open sample index pairs.
    public static func spans(_ samples: [Int16], high: Int32, low: Int32) throws -> [UInt64] {
        return try runKernel("WaveGate", capacity: 2 * samples.count) { out, size in
            bk_wavegate(samples.storageForC, samples.count, high, low, out, size)
        }
    }
}

/// Downsample mono PCM16 into min/max pairs for waveform drawing.
public enum PeakView {
    /// Each block of positive size produces two signed samples, minimum first. Includes a final partial block.
    public static func peaks(_ samples: [Int16], block: Int) throws -> [Int16] {
        guard block > 0 else { throw BloodKitError.invalidInput(module: "PeakView") }
        return try runKernel("PeakView", capacity: samples.isEmpty ? 0 : 2 * (1 + (samples.count - 1) / block)) { out, size in
            bk_peakview(samples.storageForC, samples.count, UInt64(block), out, size)
        }
    }
}

/// Measure mean squared PCM16 energy by block.
public enum BlockPower {
    /// Use 1 to UInt32.max samples per block. Includes the last partial block. Returns integer mean squares in sample units.
    public static func power(_ samples: [Int16], block: Int) throws -> [UInt64] {
        guard block > 0 else { throw BloodKitError.invalidInput(module: "BlockPower") }
        return try runKernel("BlockPower", capacity: samples.count) { out, size in
            bk_blockpower(samples.storageForC, samples.count, UInt64(block), out, size)
        }
    }
}

/// Locate runs of clipped PCM16 samples.
public enum ClipWatch {
    /// Threshold is the minimum absolute magnitude from 1 to 32768. Returns start and exclusive end pairs.
    public static func spans(_ samples: [Int16], threshold: Int) throws -> [UInt64] {
        guard threshold > 0 else { throw BloodKitError.invalidInput(module: "ClipWatch") }
        return try runKernel("ClipWatch", capacity: samples.count + 1) { out, size in
            bk_clipwatch(samples.storageForC, samples.count, UInt64(threshold), out, size)
        }
    }
}

/// Blend two equal-length PCM16 clips with a linear ramp.
public enum CrossFade {
    /// Input arrays represent a mono overlap region. First sample comes from the first input and last from the second. A singleton uses the first.
    public static func blend(_ first: [Int16], second: [Int16]) throws -> [Int16] {
        return try runKernel("CrossFade", capacity: first.count) { out, size in
            bk_crossfade(first.storageForC, first.count, second.storageForC, second.count, out, size)
        }
    }
}

/// Downmix interleaved PCM16 channels to mono.
public enum MonoMix {
    /// Channels is channel count from 1 to 256. Mean truncates toward zero.
    public static func mix(_ samples: [Int16], channels: Int) throws -> [Int16] {
        guard channels > 0 else { throw BloodKitError.invalidInput(module: "MonoMix") }
        return try runKernel("MonoMix", capacity: samples.count) { out, size in
            bk_monomix(samples.storageForC, samples.count, UInt64(channels), out, size)
        }
    }
}

/// Normalize a mono PCM16 recording to a target peak.
public enum PeakScale {
    /// Peak is the desired absolute maximum from 0 to 32767. Silent input remains silent.
    public static func normalize(_ samples: [Int16], peak: Int) throws -> [Int16] {
        guard peak >= 0 else { throw BloodKitError.invalidInput(module: "PeakScale") }
        return try runKernel("PeakScale", capacity: samples.count) { out, size in
            bk_peakscale(samples.storageForC, samples.count, UInt64(peak), out, size)
        }
    }
}

/// Locate polarity changes in signed audio.
public enum ZeroCross {
    /// Zeros inherit the previous polarity. Leading zeros are ignored. Returns sample indices.
    public static func indices(_ samples: [Int16]) throws -> [UInt64] {
        return try runKernel("ZeroCross", capacity: samples.count) { out, size in
            bk_zerocross(samples.storageForC, samples.count, out, size)
        }
    }
}
