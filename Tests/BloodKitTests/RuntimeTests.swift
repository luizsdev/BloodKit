import Dispatch
import XCTest
import BloodKit

final class RuntimeTests: XCTestCase {
    func testUnicode() throws {
        XCTAssertEqual(try TextDistance.distance("kitten", "sitting"), 3)
        XCTAssertEqual(try TextDistance.distance("🐱", ""), 1)
        XCTAssertEqual(try TextDistance.distance("é", "e\u{301}"), 2)
        XCTAssertEqual(try TextDistance.distance("", ""), 0)
    }

    func testEmptySlices() throws {
        XCTAssertEqual(try LineIndex.starts([]), [0])
        XCTAssertEqual(try ByteRuns.encode([]), [])
        XCTAssertEqual(try CrossFade.blend([], second: []), [])
        XCTAssertEqual(try PeakView.peaks([], block: 1), [])
        XCTAssertEqual(try LineIndex.starts("é\r\n🐱\n"), [0, 4, 9])
    }

    func testInvalidInputAndRecovery() throws {
        XCTAssertThrowsError(try GridSnap.snap([1], spacing: -1)) {
            XCTAssertEqual($0 as? BloodKitError, .invalidInput(module: "GridSnap"))
        }
        XCTAssertThrowsError(try InverseOrder.invert([1, 1])) {
            XCTAssertEqual($0 as? BloodKitError, .invalidInput(module: "InverseOrder"))
        }
        XCTAssertThrowsError(try PixelDiff.changes([0], after: [0], width: 1, threshold: 1))
        XCTAssertEqual(try InverseOrder.invert([1, 0]), [1, 0])
    }

    func testConcurrentCalls() {
        DispatchQueue.concurrentPerform(iterations: 32) { _ in
            do {
                let value = try TextDistance.distance("one", "once")
                XCTAssertEqual(value, 1)
                let offsets = try LineIndex.starts("a\nb")
                XCTAssertEqual(offsets, [0, 2])
            } catch {
                XCTFail("Unexpected error: \(error)")
            }
        }
    }
}
