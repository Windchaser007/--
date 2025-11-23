s1 = input().strip()
s2 = input().strip()

len_1 = len(s1)
len_2=  len(s2)
dp = [[0]*(len_2+1) for _ in range(len_2+1)]

max_length = 0
end_index = 0

for i in range(1,len_1+1):
    for j in range(1,len_2+1):
        if s1[i-1] == s2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
            if dp[i][j] > max_length:
                max_length = dp[i][j]
                end_index = i

print(s1[end_index - max_length:end_index])