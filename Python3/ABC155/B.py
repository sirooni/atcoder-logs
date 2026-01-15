input()

b = True
for i in [int(x) for x in input().split()]:
  if i%2 == 0 and i%3 != 0 and i%5 != 0: b = False

print("APPROVED" if b else "DENIED")