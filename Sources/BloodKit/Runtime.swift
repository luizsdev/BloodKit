internal import CBloodKit

public enum BloodKitError: Error, Equatable, Sendable {
    case runtimeUnavailable
    case invalidInput(module: String)
    case nativeFailure(module: String, code: Int32)
    case invalidResult(module: String)
}

extension Array where Element: FixedWidthInteger {
    // Blood requires a non-null input pointer even for a zero-length slice.
    // Wrappers always pass the original count alongside this storage.
    var storageForC: Self { isEmpty ? [0] : self }
}

/// The body runs synchronously on the entering thread. Each successful kernel
/// returns its output length plus one, reserving zero for failures.
func runKernel<T: FixedWidthInteger>(
    _ module: String, capacity: Int,
    _ body: (UnsafeMutablePointer<T>, Int) -> UInt64
) throws -> [T] {
    let size = max(1, capacity)
    var output = [T](repeating: 0, count: size)
    guard bloodkit_thread_enter() == 0 else { throw BloodKitError.runtimeUnavailable }
    defer { bloodkit_thread_leave() }
    let result = output.withUnsafeMutableBufferPointer { body($0.baseAddress!, size) }
    guard result != 0 else {
        let code = bloodkit_last_trap_code()
        if code != 0 { throw BloodKitError.nativeFailure(module: module, code: code) }
        throw BloodKitError.invalidInput(module: module)
    }
    guard result - 1 <= UInt64(size) else { throw BloodKitError.invalidResult(module: module) }
    let count = Int(result - 1)
    // Do not retain a large scratch allocation for a sparse result.
    if count < size / 2 { return Array(output.prefix(count)) }
    output.removeLast(size - count)
    return output
}
