from lassopick import run

assert run([1, 1, 2, 2, 4, 4], [0, 0, 2, 0, 2, 2, 0, 2]) == [1, 1, 0]
assert run([], [0, 0, 2, 0, 2, 2, 0, 2]) == []
print("LassoPick passed")
