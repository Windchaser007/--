def search(list,item):
    #创建寻找列表的两个边界
    low=0
    high=len(list)-1

    while low <= high:

    #定义中间量，即切分标准
        mid = int((low + high)/2)
        guess=list[mid]
    #开始切分
        if guess == item:
            return mid
    
        if guess > item:
            high=mid - 1

        else:
            low=mid + 1

    return None

my_list=[1,3,5,7,9]

result=search(my_list, -1)
print(result)
