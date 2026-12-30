class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        val=dict()
        for i in nums:
            val[i]=val.get(i,0)+1
            if val[i]>1:
                return True
        return False