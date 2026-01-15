N, K = map(int, input().split())

ans = 1
ans -= ((K-1)/N) ** 3
ans -= ((N-K)/N) ** 3
ans -= ((K-1)/N) ** 2 * (N-K+1)/N
ans -= ((N-K)/N) ** 2 * K/N

print(ans)
