def sort_arr(arr):
    for i in range(len(arr)):
        smallest_index = i
        for j in range(i+1,len(arr)):
            if arr[j] < arr[smallest_index]:
                smallest_index = j
        arr[smallest_index],arr[i] = arr[i],arr[smallest_index]
    return arr

arrs = list(map(int,input().split()))
print(*sort_arr(arrs))

