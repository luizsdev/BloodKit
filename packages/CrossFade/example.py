from crossfade import run

assert run([10, 10, 10], [0, 0, 0]) == [10, 5, 0]
print("CrossFade passed")
