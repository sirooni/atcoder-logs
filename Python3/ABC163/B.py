N, M = map(int, input().split())
for x in input().split(): N -= int(x)
print(max(N, -1))