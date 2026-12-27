from tabalign import run

assert run([65, 9, 66], 4) == [65, 32, 32, 32, 66]
assert run([], 4) == []
print("TabAlign passed")
