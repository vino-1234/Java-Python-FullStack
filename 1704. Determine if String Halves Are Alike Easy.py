class Solution(object):
    def halvesAreAlike(self, s):
        """
        :type s: str
        :rtype: bool
        """
        vowels = "aeiouAEIOU"
        count1 = 0
        count2 = 0

        mid = len(s) // 2

        for i in range(mid):
            if s[i] in vowels:
                count1 += 1

        for i in range(mid, len(s)):
            if s[i] in vowels:
                count2 += 1

        return count1 == count2