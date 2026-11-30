class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        else:
            sMap, tMap = dict(), dict()
            for sChar, tChar in zip(s, t):
                sMap[sChar] = sMap.get(sChar, 0) + 1
                tMap[tChar] = tMap.get(tChar, 0) + 1
            return sMap == tMap