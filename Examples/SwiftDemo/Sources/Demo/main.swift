import BloodKit

print("Edit distance:", try TextDistance.distance("kitten", "sitting"))
print("Line offsets:", try LineIndex.starts("one\ntwo"))
print("Grayscale:", try GrayPlane.grayscale([255, 0, 0, 255]))
print("Audio peaks:", try PeakView.peaks([-5, 9, 4, -1], block: 3))
print("Rolling totals:", try RollingSum.totals([5, -4, 6, 8], window: 2))
print("Merged ranges:", try RangeMerge.merge([0, 4, 2, 6]))
print("Snapped coordinates:", try GridSnap.snap([-15, 5, 21], spacing: 10))
