from linefold import run

assert run([65, 13, 10, 66, 13]) == [65, 10, 66, 10]
assert run([]) == []
print("LineFold passed")
