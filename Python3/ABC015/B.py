N = int(input())
nums = 0
bugs = 0
for x in [int(t) for t in input().split()]:
  if x == 0: continue
  nums += 1
  bugs += x

print((bugs + (nums-1)) // nums)