class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # seen=set(nums)
        # seen.sort()
        # consec=[]
        # if len(nums)==0:
        #     return 0
        # elif len(nums)==1:
        #     return 1
        # elif len(nums)==2 and nums[0]==nums[1]:
        #     return 1
        # else:
        #     for i in range(len(seen)):
        #         if seen[i+1]-seen[i]==1:
        #             consec.append(seen[i])
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1

                while current + 1 in num_set:
                    current = current + 1
                    length += 1

                longest = max(longest, length)

        return longest