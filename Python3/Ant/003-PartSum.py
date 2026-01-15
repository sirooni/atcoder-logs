n = int(input())
a = [int(x) for x in input().split()]
k = int(input())

def dfs(i, x):
	if x == k: return True
	if i == n: return False
	return dfs(i+1, x+a[i]) or dfs(i+1, x)

print("Yes" if dfs(0, 0) else "No")