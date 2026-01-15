ans = 0
for s in input().split("+"):
  flg = True
  for n in s.split("*"):
    if int(n) == 0: flg = False
  if flg: ans += 1
print(ans)