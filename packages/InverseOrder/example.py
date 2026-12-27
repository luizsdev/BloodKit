from inverseorder import run

assert run([2, 0, 3, 1]) == [1, 3, 0, 2]
assert run([]) == []
print("InverseOrder passed")
