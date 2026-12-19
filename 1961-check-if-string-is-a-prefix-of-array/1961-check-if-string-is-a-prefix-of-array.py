class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        a=""
        b=[]
        for i in words:
            a+=i
            b.append(a)
        return s in b

        