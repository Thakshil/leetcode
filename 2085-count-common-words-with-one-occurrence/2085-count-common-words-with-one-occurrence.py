class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        x=0
        for i in words1:
            if i in words2 and (words1.count(i)==1 and words2.count(i)==1):
                x+=1
        return x
        