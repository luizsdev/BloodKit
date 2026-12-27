from pathclean import run

assert run([0, 0, 1, 1, 1, 1, 2, 2, 1, 1]) == [0, 0, 2, 2, 1, 1]
assert run([]) == []
print("PathClean passed")
