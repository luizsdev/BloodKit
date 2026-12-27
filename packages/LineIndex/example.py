from lineindex import starts

assert starts(b"a\r\nb\rc\n") == [0, 3, 5, 7]
assert starts(b"") == [0]
print("LineIndex passed")
