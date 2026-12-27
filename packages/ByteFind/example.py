from bytefind import run

assert run([65, 65, 65], [65, 65]) == [0, 1]
assert run([], [65, 65]) == []
print("ByteFind passed")
