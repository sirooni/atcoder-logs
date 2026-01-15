S = input()
f = ""
b = ""

rev = False

for i in range(int(input())):
  t = input().split()
  if t[0] == "1":
    rev ^= True
    tmp = f
    f = b
    b = tmp
  elif t[1] == "1":
    f += t[2]
  else:
    b += t[2]

if rev: S = S[::-1]

f = f[::-1]
print(f + S + b)
