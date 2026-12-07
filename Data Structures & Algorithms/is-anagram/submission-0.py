class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(sorted(s))!=len(sorted(t)):
            return False
        else:
            if "".join(sorted(s))=="".join(sorted(t)):
                return True
            else:
                return False
        
        