class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=[]
        for i in s:
            if i.isalnum():
                a.append(i.lower())
        x = a.copy()
        a.reverse()
        if x == a:
            return True
        else:
            return False