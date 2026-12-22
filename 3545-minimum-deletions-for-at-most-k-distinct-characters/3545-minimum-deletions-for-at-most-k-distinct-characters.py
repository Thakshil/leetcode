class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        x=[]
        for i in set(s):
            x.append([s.count(i),i])
        x.sort(reverse=True)
        y=x[k:]
        if y:
            z=0
            for j in y:
                z+=j[0]
            return z
        return 0
        