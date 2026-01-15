s = input()
a = s.count("0")
b = s.count("1")
print(2*(a if a<b else b))