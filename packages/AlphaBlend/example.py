from alphablend import run

assert run([255, 0, 0, 128, 0, 0, 0, 0], [0, 0, 255]) == [128, 0, 127, 0, 0, 255]
assert run([], [0, 0, 255]) == []
print("AlphaBlend passed")
