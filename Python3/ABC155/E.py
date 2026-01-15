s = 0
for c in input():
  x = int(c)
  s += min(x, 10-x+1)
  print(c, s)

print(s)