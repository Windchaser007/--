def feb(n):
    if int(n) <= 1:
        return 1
    dp=[0]*(n+1)   #这是一个列表推导式，指创造一个有n+1个元素的数组其中元素全部为0
    dp[0]=1
    dp[1]=1
    for i in range(2,n+1):
        dp[i] = dp[i-1] +dp[i-2]    #递归的思想

    return dp[n]

print(feb(99))

