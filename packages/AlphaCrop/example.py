from alphacrop import bounds

assert bounds(bytes(15) + bytes([255]), 2) == [1, 1, 2, 2]
assert bounds(bytes(8), 1) == []
print("AlphaCrop passed")
