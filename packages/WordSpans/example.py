from wordspans import run

assert run([32, 65, 9, 66, 67]) == [1, 2, 3, 5]
assert run([]) == []
print("WordSpans passed")
