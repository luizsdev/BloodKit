from byteruns import encode

assert encode(b"AAAB") == bytes([3, 65, 1, 66])
assert encode(bytes(256)) == bytes([255, 0, 1, 0])
print("ByteRuns passed")
