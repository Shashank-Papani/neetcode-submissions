class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        for i in s:
            if i in d:
                d[i] += 1
            if i not in d:
                d[i] = 1
        
        for i in t:
            if i in d:
                d[i] -= 1
            if i not in d:
                return False
        
        for i in d:
            if d[i] != 0:
                return False

        return True
            
        