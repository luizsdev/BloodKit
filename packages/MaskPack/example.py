from maskpack import run

assert run([255, 0, 10, 11, 0, 0, 0, 1, 20], 10) == [176, 128]
assert run([], 10) == []
print("MaskPack passed")
