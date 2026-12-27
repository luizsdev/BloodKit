from integralplane import run

assert run([1, 2, 3, 4], 2) == [1, 3, 4, 10]
assert run([], 2) == []
print("IntegralPlane passed")
