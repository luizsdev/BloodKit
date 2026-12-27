from monomix import run

assert run([100, -50, -300, 100], 2) == [25, -100]
assert run([], 2) == []
print("MonoMix passed")
