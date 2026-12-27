from zerocross import run

assert run([0, -2, 0, 4, 2, -1]) == [3, 5]
assert run([]) == []
print("ZeroCross passed")
