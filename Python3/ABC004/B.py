A = [ input() for _ in range(4) ]
B = [ s[::-1] for s in A[::-1] ]

for s in B: print(s)
