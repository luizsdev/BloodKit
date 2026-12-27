from csvrows import run

assert run([34, 65, 10, 66, 34, 13, 10, 67, 10]) == [0, 7]
assert run([]) == []
print("CsvRows passed")
