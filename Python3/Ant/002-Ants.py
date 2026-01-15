L = int(input())
n = int(input())
x = [int(x) for x in input().split()]

ans1 = 0
ans2 = 0

for i in range(n):
	a = x[i]
	b = L - x[i]
	if a > b: a, b = b, a
	if ans1 < a: ans1 = a
	if ans2 < b: ans2 = b

print("min = " + str(ans1))
print("max = " + str(ans2))