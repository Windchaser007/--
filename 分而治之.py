def sum(nums):
    if nums == []:
        return 0
    else:
        res=nums.pop(0) + sum(nums)

    return res

ves=sum([41,55,22])
print(ves)