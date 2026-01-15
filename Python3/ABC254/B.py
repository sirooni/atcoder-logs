N = int(input())

old = []
arr = []
for i in range(N):
	k = i + 1
	arr = [0] * k
	for j in range(k):
		arr[j] = 1 if j == 0 or j == k-1 else old[j-1] + old[j]
	old = arr
	print(" ".join([str(x) for x in arr]))