from sessionsplit import run

assert run([1, 4, 10, 11], 3) == [0, 2, 2, 4]
assert run([], 3) == []
print("SessionSplit passed")
