ans = ""
for c in input():
  if c == "0": ans += "0"
  elif c == "1": ans += "1"
  else: ans = ans[:-1]

print(ans)