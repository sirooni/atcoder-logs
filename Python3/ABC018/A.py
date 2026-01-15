arr = [int(input()) for _ in range(3)]
a = sorted(arr, reverse=True)

for v in arr: print(a.index(v)+1)
