class Solution:
    def secondHighest(self, s: str) -> int:
        a=set()
        for i in s:
            if i.isdigit():
                a.add(i)
        a=sorted(a,reverse=True)
        if len(a)>=2:
            return int(a[1])
        return -1
        
        