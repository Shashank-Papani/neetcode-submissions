class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        count = 0

        for i in nums:
            s.add(i)
            count += 1

        if len(s) < count:
            return True
        else:
            return False