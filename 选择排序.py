def findsmallest(arr):
    smallest=arr[0]#存储初始最小值
    smallest_index=0#存储索引

    for i in range(1,len(arr)):
        if arr[i] < smallest:
            smallest=arr[i]
            smallest_index=i
        
    return smallest_index

def selectsmallest(arr):
    NewArr=[]
    for i in range(len(arr)):
        smallest=findsmallest(arr)
        NewArr.append(arr.pop(smallest))
    return NewArr

list=selectsmallest([30,45,23,567,31])
print(*list)


