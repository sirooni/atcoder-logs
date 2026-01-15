N = int(input())
print(str(N//3600).zfill(2) + ":" + str(N%3600//60).zfill(2) + ":" + str(N%60).zfill(2))