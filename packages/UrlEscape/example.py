from urlescape import run

assert run([65, 32, 47]) == [65, 37, 50, 48, 37, 50, 70]
assert run([]) == []
print("UrlEscape passed")
