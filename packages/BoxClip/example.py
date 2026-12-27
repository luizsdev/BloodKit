from boxclip import run

assert run([-1, 2, 4, 8, 9, 9, 10, 10], [0, 0, 5, 5]) == [0, 2, 4, 5, 0, 0, 0, 0]
assert run([], [0, 0, 5, 5]) == []
print("BoxClip passed")
