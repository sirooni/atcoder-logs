n = int(input())
a = sorted([int(x) for x in input().split()], reverse=True)

i = 0
while True:
	if i == n-2:
		print(0)
		break
	if a[i] <= a[i+1] + a[i+2]:
		print(a[i]+a[i+1]+a[i+2])
		break
	i += 1
