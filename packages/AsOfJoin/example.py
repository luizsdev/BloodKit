from asofjoin import run

assert run([1, 3, 4, 9], [2, 3, 3, 8]) == [-1, 2, 2, 3]
assert run([], [2, 3, 3, 8]) == []
print("AsOfJoin passed")
