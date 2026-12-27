from blockpower import run

assert run([3, 4, -32768], 2) == [12, 1073741824]
assert run([], 2) == []
print("BlockPower passed")
