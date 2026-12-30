class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        z=0
        for i in arr:
            if arr.count(i)==1:
                z+=1
            if z==k:
                return i
        return ""
        