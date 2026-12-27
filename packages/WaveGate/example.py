from wavegate import spans

assert spans([0, -10, 7, 2, 15], 10, 3) == [1, 3, 4, 5]
assert spans([-32768, 0], 32768, 0) == [0, 1]
print("WaveGate passed")
