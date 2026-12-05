class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmaps = {}
        hmapt = {}
        for ch in s:
            hmaps[ch] = hmaps.get(ch,0) + 1
        for ch in t:
            hmapt[ch] = hmapt.get(ch,0) + 1
        if len(hmaps.keys()) != len(hmapt.keys()):
            return False
        for k,v in hmaps.items():
            if hmaps.get(k,0) != hmapt.get(k,0):
                return False
        return True
        