from freeslots import run

assert run([1, 3, 2, 4, 6, 9], [0, 8]) == [0, 1, 4, 6]
assert run([], [0, 8]) == [0, 8]
print("FreeSlots passed")
