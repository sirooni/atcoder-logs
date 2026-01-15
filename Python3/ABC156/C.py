input()
X = [int(x) for x in input().split()]
P = round(sum(X)/len(X))

S = 0
for x in X:
  S += (P-x)**2

print(S)
