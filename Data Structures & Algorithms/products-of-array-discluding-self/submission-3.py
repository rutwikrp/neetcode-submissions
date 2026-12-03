class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # left=[]
        # right=[]
        out=[]
        # for i in range(len(nums)):
        #     # re=nums[i]
        #     # nums.pop(i)
        #     # out.append(math.prod(nums))
        #     # nums.insert(i,re)
        #     left.append(math.prod(nums[i+1:]))
        #     right.append(math.prod(nums[:i]))
        # for j in range(len(nums)):
        #     out.append(left[j]*right[j])
        # return out
        product=1
        product2=1
        res1=[]
        res2=[]
        for i in range(len(nums)):
            res1.append(product)
            product *= nums[i]
        for i in reversed(range(len(nums))):
            res2.append(product2)
            product2*=nums[i]

        right=reversed(res2)
        right=list(right)
        for i in range(len(right)):
            out.append(res1[i]*right[i])
        return out



