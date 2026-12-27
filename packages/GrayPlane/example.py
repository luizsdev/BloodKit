from grayplane import run

assert run([255, 0, 0, 255, 0, 255, 0, 255]) == [77, 149]
assert run([]) == []
print("GrayPlane passed")
