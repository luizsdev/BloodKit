from hysteresis import run

assert run([0, 7, 5, 3, 6], [3, 7]) == [0, 1, 1, 0, 0]
assert run([], [3, 7]) == []
print("Hysteresis passed")
