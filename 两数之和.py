def search(nums,target):
    for i in range(len(nums)):
        res=target - nums[i]

        if res in nums[i+1:]:
            subscript=nums[i+1:].index(res) + i+1
            print(f"[{i},{subscript}]")
        else:
            return None
        
vex=search([3,7,2,6,9],10)

        
