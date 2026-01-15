W, a, b = map(int, input().split())
a, b = sorted([a, b])
print(max(0, b-(a+W)))