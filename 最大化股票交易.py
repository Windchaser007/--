N = int(input())
A = list(map(int,input().split()))

dp = [[0]*(len(A) + 1) for _ in range(len(A) + 1)]

max_money = 0

for i in range(1,len(A)+1):
  for j in range(i,len(A)+1):
    if A[i-1] - A[j-1] > max_money:
      max_money = A[i-1] - A[j-1]
      

print(max_money)