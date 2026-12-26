class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[]
        for i in set(bulbs):
            if bulbs.count(i)%2!=0:
                a.append(i)
        a.sort()
        return a
        