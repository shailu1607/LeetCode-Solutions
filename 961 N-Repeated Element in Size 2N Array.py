from collections import Counter
class Solution:
    def repeatedNTimes(self, nums):
        n = len(nums)
        count = Counter(nums)
        max_key = max(count, key=count.get)
        return max_key
