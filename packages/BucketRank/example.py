from bucketrank import run

assert run([5, 10, -2, 0], [0, 10]) == [1, 2, 0, 1]
assert run([], [0, 10]) == []
print("BucketRank passed")
