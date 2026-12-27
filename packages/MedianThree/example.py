from medianthree import run

assert run([2, 99, 3, 4]) == [2, 3, 4, 4]
assert run([]) == []
print("MedianThree passed")
