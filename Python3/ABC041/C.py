N = int(input())
arr = [(i, int(x)) for i,x in enumerate(input().split())]
arr.sort(key=lambda x: x[1], reverse=True)
for i,v in arr: print(i+1)