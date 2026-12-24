class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        """
        time complexity: o(n)
        space complexity: O(n) 
        """
        traverse = set() 
        for i in nums:
            if i in traverse:
                return True
            traverse.add(i)
        return False