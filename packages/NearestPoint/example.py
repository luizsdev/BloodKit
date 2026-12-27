from nearestpoint import run

assert run([0, 0, 5, 4, 8, 8], [4, 4]) == [1, 1]
assert run([], [4, 4]) == []
print("NearestPoint passed")
