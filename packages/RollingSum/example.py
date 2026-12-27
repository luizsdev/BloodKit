from rollingsum import totals

assert totals([5, -4, 6, 8], 2) == [1, 2, 14]
assert totals([1], 2) == []
print("RollingSum passed")
