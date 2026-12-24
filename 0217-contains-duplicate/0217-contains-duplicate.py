class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        traverse_seen = set(nums)
        return len(traverse_seen) != len(nums) 