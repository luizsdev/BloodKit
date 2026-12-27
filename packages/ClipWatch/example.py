from clipwatch import run

assert run([0, -32768, 32767, 0, 32767], 32767) == [1, 3, 4, 5]
assert run([], 32767) == []
print("ClipWatch passed")
