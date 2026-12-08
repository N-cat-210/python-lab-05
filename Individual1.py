import string

a = {"a", "b", "h", "j", "l"}
b = {"b", "c", "h", "l", "r", "v"}
c = {"j", "k", "n", "t", "z"}
d = {"b", "i", "k", "v", "w"}

u = set(string.ascii_lowercase)

x = (a or b) and c
print(f"X = {sorted(x)}")

y = ((u - a) and (u - b)) - (c or d)
print(f"Y = {sorted(y)}")