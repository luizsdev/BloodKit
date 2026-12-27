from rangemerge import merge

assert merge([-3, 0, 0, 4, 2, 6, 8, 9]) == [-3, 6, 8, 9]
assert merge([0, 0]) == []
print("RangeMerge passed")
