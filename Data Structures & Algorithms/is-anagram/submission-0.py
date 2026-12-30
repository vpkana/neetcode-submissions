class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        vector=[0]*26
        for i in s:
            index=ord(i)-97
            vector[index]+=1
        for i in t:
            index=ord(i)-97
            vector[index]-=1
        for i in vector:
            if i!=0:
                return False
        return True