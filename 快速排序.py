def quicksort(arr):
    if len(arr) < 2:
        return arr
    
    pivot=arr[0]
    low=[i for i in arr[1:] if i <= pivot]
    high=[i for i in arr[1:] if i > pivot]

    return quicksort(low) + [pivot] + quicksort(high)

ves=quicksort([33,24,67,89,434])
print(ves)