class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        filtered_input = "".join([ch for ch in s if ch.isalnum()]).lower()
        return filtered_input == filtered_input[::-1]