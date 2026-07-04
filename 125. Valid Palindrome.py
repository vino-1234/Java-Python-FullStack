class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        text = ""
        for ch in s:
            if ch.isalnum():
                text += ch.lower()
        return text == text[::-1]