from gridsnap import run

assert run([-15, -1, 5, 21], 10) == [-20, 0, 10, 20]
assert run([], 10) == []
print("GridSnap passed")
