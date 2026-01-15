R, C = map(int, input().split())
X, Y = map(int, input().split())
D, L = map(int, input().split())

MOD = 10**9 + 7

ans = (R-X+1) * (C-L+1)
ans *= 