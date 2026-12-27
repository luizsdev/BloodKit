from gapfill import run

assert run([0, -2147483648, -2147483648, 9]) == [0, 3, 6, 9]
assert run([]) == []
print("GapFill passed")
