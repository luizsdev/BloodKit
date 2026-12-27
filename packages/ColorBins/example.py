from colorbins import histogram

assert histogram(bytes([255, 0, 0, 255]))[448] == 1
assert sum(histogram(bytes(8))) == 0
print("ColorBins passed")
