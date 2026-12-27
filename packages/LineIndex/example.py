from lineindex import starts

assert starts(b"a\r\nb\rc\n") == [0, 3, 5, 7]
assert starts(b"") == [0]
for bad in ([-1], [256]):
    try:
        starts(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected an out-of-range byte to fail")
print("LineIndex passed")
