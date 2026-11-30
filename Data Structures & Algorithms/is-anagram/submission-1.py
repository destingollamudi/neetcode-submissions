class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        else:
            hMap = dict()
            for sChar, tChar in zip(s, t):
                hMap[sChar] = hMap.get(sChar, 0) + 1
                hMap[tChar] = hMap.get(tChar, 0) - 1
            return all( v == 0 for v in hMap.values())