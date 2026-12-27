from pixeldiff import diff

assert diff(bytes(8), bytes(7) + bytes([20]), 2, 20) == [1, 0, 2, 1, 1]
assert diff(bytes(4), bytes([1, 2, 3, 4]), 1, 5) == []
print("PixelDiff passed")
