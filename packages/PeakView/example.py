from peakview import peaks

assert peaks([-5, 9, 4, -1], 3) == [-5, 9, -1, -1]
assert peaks([], 2) == []
print("PeakView passed")
