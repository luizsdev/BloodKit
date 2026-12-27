from stepdelta import run

assert run([2147483647, 0, -2147483648], 2) == [-4294967295]
assert run([], 2) == []
print("StepDelta passed")
