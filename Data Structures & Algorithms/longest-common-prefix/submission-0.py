class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans=strs[0]
        for i in strs:
            j=0
            while(j<len(ans) and j<len(i)):
                if ans[j]!=i[j]:
                    break
                j+=1
            ans=ans[:j]
        return ans