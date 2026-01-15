ans = True
w = input()
for c in w: ans &= w.count(c)%2 == 0
print("Yes" if ans else "No")