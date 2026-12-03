class Solution:
    def countBits(self, n: int) -> List[int]:
        count=[]
        for i in range(n+1):
            binary = f"{i:b}"
            count.append(binary.count('1'))

        return count