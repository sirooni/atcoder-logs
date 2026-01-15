S = input()
ans = -1
old = ""
for c in S:
  if old != c:
    old = c
    ans += 1

print(ans)
