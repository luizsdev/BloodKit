from peakscale import run

assert run([500, 0, -1000], 100) == [50, 0, -100]
assert run([], 100) == []
print("PeakScale passed")
