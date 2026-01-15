C = input().count
T = int(input())
x = abs(C("R") - C("L"))
y = abs(C("U") - C("D"))

if T == 1:
  for _ in range(C("?")):
    if x <= y: x += 1
    else: y += 1
else:
  for _ in range(C("?")):
    if x >= y: x = abs(x-1)
    else: y = abs(y-1)

print(x+y)