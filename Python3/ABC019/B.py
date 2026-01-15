S = input()
ans = ""
old = ""
num = 0
for c in S:
  if c == old:
    num += 1
  else:
    if old != "": ans += old + str(num)
    old = c
    num = 1

if num > 0:
  ans += old + str(num)

print(ans)