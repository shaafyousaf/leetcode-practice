class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lenS = len(s)
        lenT = len(t)

        if lenS != lenT:
            return False
        elif lenS == 1 and lenT == 1:
            if s[0] == t[0]:
                return True
            else:
                return False
        else:
            thisdict = {}
            for i in range(len(s)):
                if thisdict.get(s[i]) != None:
                    thisdict[s[i]] += 1
                else:
                    thisdict[s[i]] = 1
            
            for i in range(len(s)):
                if thisdict.get(t[i]) != None:
                    thisdict[t[i]] += 1
                else:
                    return False


            for l, r in thisdict.items():
                # check if even
                if r % 2 != 0:
                    return False
            
            return True