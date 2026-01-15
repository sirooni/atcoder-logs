A = sorted([ int(input()) for _ in range(2) ])
print( min(A[1]-A[0], 10-A[1]+A[0]) )