from edgemap import run

assert run([10, 15, 0, 100], 2) == [0, 5, 10, 100]
assert run([], 2) == []
print("EdgeMap passed")
