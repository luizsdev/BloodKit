internal import CBloodKit

/// Clip bounding boxes to a viewport.
public enum BoxClip {
    /// Inputs are flat Int32 rectangles [left, top, right, bottom] and a single viewport. Outputs retain input order with four zeros for no positive-area overlap.
    public static func clip(_ boxes: [Int32], viewport: [Int32]) throws -> [Int32] {
        return try runKernel("BoxClip", capacity: boxes.count) { out, size in
            bk_boxclip(boxes.storageForC, boxes.count, viewport.storageForC, viewport.count, out, size)
        }
    }
}

/// Snap signed coordinates to the nearest grid line.
public enum GridSnap {
    /// Use a spacing between 1 and Int32.max. Halfway ties round away from zero. Int64 output handles snapped values beyond Int32.
    public static func snap(_ coordinates: [Int32], spacing: Int) throws -> [Int64] {
        guard spacing > 0 else { throw BloodKitError.invalidInput(module: "GridSnap") }
        return try runKernel("GridSnap", capacity: coordinates.count) { out, size in
            bk_gridsnap(coordinates.storageForC, coordinates.count, UInt64(spacing), out, size)
        }
    }
}

/// Select points inside a freehand polygon.
public enum LassoPick {
    /// First array contains Int16 XY points. Second is a closed-by-implication polygon with at least three vertices. Returns an even-odd inclusion mask including boundary hits.
    public static func mask(_ points: [Int16], polygon: [Int16]) throws -> [UInt8] {
        return try runKernel("LassoPick", capacity: points.count / 2) { out, size in
            bk_lassopick(points.storageForC, points.count, polygon.storageForC, polygon.count, out, size)
        }
    }
}

/// Find the closest point to a pointer location.
public enum NearestPoint {
    /// Flat signed 16-bit XY pairs and one target XY pair. Returns first nearest point index and squared distance. Empty input returns no values.
    public static func nearest(_ points: [Int16], target: [Int16]) throws -> [UInt64] {
        return try runKernel("NearestPoint", capacity: 2) { out, size in
            bk_nearestpoint(points.storageForC, points.count, target.storageForC, target.count, out, size)
        }
    }
}

/// Remove repeated vertices and redundant straight-line points.
public enum PathClean {
    /// Open path of flat Int16 XY pairs. Preserves direction reversals and endpoints.
    public static func simplify(_ points: [Int16]) throws -> [Int16] {
        return try runKernel("PathClean", capacity: points.count) { out, size in
            bk_pathclean(points.storageForC, points.count, out, size)
        }
    }
}

/// Measure signed polygon area without floating-point rounding.
public enum PolygonArea {
    /// Flat signed 16-bit XY pairs with at least three vertices. Implicit closing edge. Returns twice the signed area. Positive is counterclockwise for upward Y.
    public static func twiceSignedArea(_ points: [Int16]) throws -> Int64 {
        let result: [Int64] = try runKernel("PolygonArea", capacity: 1) { out, size in
            bk_polygonarea(points.storageForC, points.count, out, size)
        }
        guard let value = result.first else { throw BloodKitError.invalidResult(module: "PolygonArea") }
        return value
    }
}
