A = [int(x) for x in input().split()]

S = []
for i in range(2**5):
  arr = [i>>j&1 for j in range(5)]
  if sum(arr) != 3: continue
  S.append(sum([A[j] if arr[j] == 1 else 0 for j in range(5)]))

S = sorted(S, reverse=True)
print(S[2])