from setoverlap import run

assert run([1, 1, 2, 4], [1, 1, 3, 4]) == [1, 4]
assert run([], [1, 1, 3, 4]) == []
print("SetOverlap passed")
