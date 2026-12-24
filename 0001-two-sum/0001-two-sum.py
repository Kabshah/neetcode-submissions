class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        """
        time c: O(n)
        sc:O(n)
        """
        saw = {}
        for i in range(len(nums)):
            complementary_indice = target - nums[i]
            #print("all complementary indices as of now are: " , complementary_indice)
            if complementary_indice in saw:
                return [saw[complementary_indice],i]
            saw[nums[i]] = i
            #print(saw)
        #print("All nos in dic: ", saw)