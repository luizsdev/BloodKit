from textdistance import distance

assert distance("kitten", "sitting") == 3
assert distance("🐱", "") == 1
assert distance("ação", "ação") == 0
print("TextDistance passed")
