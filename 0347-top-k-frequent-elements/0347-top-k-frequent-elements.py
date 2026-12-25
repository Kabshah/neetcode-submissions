class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        "TC: O(nlogn), sc:O(n)"
        count = {}

        for n in nums:
            if n not in count:
                count[n] =1 
                # print(count)
            else:
                count[n] +=1

        topk = sorted(count,key=count.get,reverse=True)[:k]
        return topk