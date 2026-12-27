import XCTest
import BloodKit

final class ModuleTests: XCTestCase {

    func testPixelDiff() throws {
        XCTAssertEqual(try PixelDiff.changes([0, 0, 0, 0], after: [1, 1, 1, 1], width: 1, threshold: 1), [0, 0, 1, 1, 1])
    }

    func testAlphaCrop() throws {
        XCTAssertEqual(try AlphaCrop.bounds([0, 0, 0, 0, 0, 0, 0, 255], width: 2, threshold: 1), [1, 0, 2, 1])
    }

    func testColorBins() throws {
        let bins = try ColorBins.histogram([255, 0, 0, 255])
        XCTAssertEqual(bins.count, 512)
        XCTAssertEqual(bins[448], 1)
    }

    func testAlphaBlend() throws {
        XCTAssertEqual(try AlphaBlend.blend([255, 0, 0, 128, 0, 0, 0, 0], background: [0, 0, 255]), [128, 0, 127, 0, 0, 255])
    }

    func testGrayPlane() throws {
        XCTAssertEqual(try GrayPlane.grayscale([255, 0, 0, 255, 0, 255, 0, 255]), [77, 149])
    }

    func testEdgeMap() throws {
        XCTAssertEqual(try EdgeMap.edges([10, 15, 0, 100], width: 2), [0, 5, 10, 100])
    }

    func testIntegralPlane() throws {
        XCTAssertEqual(try IntegralPlane.sums([1, 2, 3, 4], width: 2), [1, 3, 4, 10])
    }

    func testMaskPack() throws {
        XCTAssertEqual(try MaskPack.pack([255, 0, 10, 11, 0, 0, 0, 1, 20], threshold: 10), [176, 128])
    }

    func testRotateTile() throws {
        XCTAssertEqual(try RotateTile.clockwise([1, 2, 3, 4, 5, 6], width: 3), [4, 1, 5, 2, 6, 3])
    }

    func testWaveGate() throws {
        XCTAssertEqual(try WaveGate.spans([0, -10, 7, 2, 15], high: 10, low: 3), [1, 3, 4, 5])
    }

    func testPeakView() throws {
        XCTAssertEqual(try PeakView.peaks([-5, 9, 4, -1], block: 3), [-5, 9, -1, -1])
    }

    func testBlockPower() throws {
        XCTAssertEqual(try BlockPower.power([3, 4, -32768], block: 2), [12, 1073741824])
    }

    func testClipWatch() throws {
        XCTAssertEqual(try ClipWatch.spans([0, -32768, 32767, 0, 32767], threshold: 32767), [1, 3, 4, 5])
    }

    func testCrossFade() throws {
        XCTAssertEqual(try CrossFade.blend([10, 10, 10], second: [0, 0, 0]), [10, 5, 0])
    }

    func testMonoMix() throws {
        XCTAssertEqual(try MonoMix.mix([100, -50, -300, 100], channels: 2), [25, -100])
    }

    func testPeakScale() throws {
        XCTAssertEqual(try PeakScale.normalize([500, 0, -1000], peak: 100), [50, 0, -100])
    }

    func testZeroCross() throws {
        XCTAssertEqual(try ZeroCross.indices([0, -2, 0, 4, 2, -1]), [3, 5])
    }

    func testTextDistance() throws {
        XCTAssertEqual(try TextDistance.distance([97, 98], [97, 98, 99]), 1)
    }

    func testLineIndex() throws {
        XCTAssertEqual(try LineIndex.starts([65, 13, 10, 66, 10]), [0, 3, 5])
    }

    func testByteRuns() throws {
        XCTAssertEqual(try ByteRuns.encode([1, 1, 2]), [2, 1, 1, 2])
    }

    func testByteFind() throws {
        XCTAssertEqual(try ByteFind.offsets([65, 65, 65], needle: [65, 65]), [0, 1])
    }

    func testCsvRows() throws {
        XCTAssertEqual(try CsvRows.starts([34, 65, 10, 66, 34, 13, 10, 67, 10]), [0, 7])
    }

    func testLineFold() throws {
        XCTAssertEqual(try LineFold.normalize([65, 13, 10, 66, 13]), [65, 10, 66, 10])
    }

    func testTabAlign() throws {
        XCTAssertEqual(try TabAlign.expand([65, 9, 66], width: 4), [65, 32, 32, 32, 66])
    }

    func testUrlEscape() throws {
        XCTAssertEqual(try UrlEscape.encode([65, 32, 47]), [65, 37, 50, 48, 37, 50, 70])
    }

    func testWordSpans() throws {
        XCTAssertEqual(try WordSpans.spans([32, 65, 9, 66, 67]), [1, 2, 3, 5])
    }

    func testRollingSum() throws {
        XCTAssertEqual(try RollingSum.totals([5, -4, 6, 8], window: 2), [1, 2, 14])
    }

    func testMedianThree() throws {
        XCTAssertEqual(try MedianThree.filter([2, 99, 3, 4]), [2, 3, 4, 4])
    }

    func testStepDelta() throws {
        XCTAssertEqual(try StepDelta.differences([2147483647, 0, -2147483648], lag: 2), [-4294967295])
    }

    func testLocalPeaks() throws {
        XCTAssertEqual(try LocalPeaks.indices([0, 5, 5, 1, 7, 2]), [1, 4])
    }

    func testBucketRank() throws {
        XCTAssertEqual(try BucketRank.ranks([5, 10, -2, 0], thresholds: [0, 10]), [1, 2, 0, 1])
    }

    func testGapFill() throws {
        XCTAssertEqual(try GapFill.interpolate([0, -2147483648, -2147483648, 9]), [0, 3, 6, 9])
    }

    func testHysteresis() throws {
        XCTAssertEqual(try Hysteresis.states([0, 7, 5, 3, 6], thresholds: [3, 7]), [0, 1, 1, 0, 0])
    }

    func testRangeMerge() throws {
        XCTAssertEqual(try RangeMerge.merge([-3, 0, 0, 4, 2, 6, 8, 9]), [-3, 6, 8, 9])
    }

    func testAsOfJoin() throws {
        XCTAssertEqual(try AsOfJoin.indices([1, 3, 4, 9], references: [2, 3, 3, 8]), [-1, 2, 2, 3])
    }

    func testFreeSlots() throws {
        XCTAssertEqual(try FreeSlots.gaps([1, 3, 2, 4, 6, 9], window: [0, 8]), [0, 1, 4, 6])
    }

    func testGroupTotals() throws {
        XCTAssertEqual(try GroupTotals.totals([2, 2, 5], values: [10, -3, 8]), [2, 7, 5, 8])
    }

    func testInverseOrder() throws {
        XCTAssertEqual(try InverseOrder.invert([2, 0, 3, 1]), [1, 3, 0, 2])
    }

    func testSessionSplit() throws {
        XCTAssertEqual(try SessionSplit.spans([1, 4, 10, 11], maxGap: 3), [0, 2, 2, 4])
    }

    func testSetOverlap() throws {
        XCTAssertEqual(try SetOverlap.intersection([1, 1, 2, 4], second: [1, 1, 3, 4]), [1, 4])
    }

    func testBoxClip() throws {
        XCTAssertEqual(try BoxClip.clip([-1, 2, 4, 8, 9, 9, 10, 10], viewport: [0, 0, 5, 5]), [0, 2, 4, 5, 0, 0, 0, 0])
    }

    func testGridSnap() throws {
        XCTAssertEqual(try GridSnap.snap([-15, -1, 5, 21], spacing: 10), [-20, 0, 10, 20])
    }

    func testLassoPick() throws {
        XCTAssertEqual(try LassoPick.mask([1, 1, 2, 2, 4, 4], polygon: [0, 0, 2, 0, 2, 2, 0, 2]), [1, 1, 0])
    }

    func testNearestPoint() throws {
        XCTAssertEqual(try NearestPoint.nearest([0, 0, 5, 4, 8, 8], target: [4, 4]), [1, 1])
    }

    func testPathClean() throws {
        XCTAssertEqual(try PathClean.simplify([0, 0, 1, 1, 1, 1, 2, 2, 1, 1]), [0, 0, 2, 2, 1, 1])
    }

    func testPolygonArea() throws {
        XCTAssertEqual(try PolygonArea.twiceSignedArea([0, 0, 3, 0, 0, 3]), 9)
    }
}
