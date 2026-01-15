N = int(input())
A = [0] * N

for x in input().split(): A[int(x) - 1] += 1
for x in A: print(x)
