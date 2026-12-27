from localpeaks import run

assert run([0, 5, 5, 1, 7, 2]) == [1, 4]
assert run([]) == []
print("LocalPeaks passed")
