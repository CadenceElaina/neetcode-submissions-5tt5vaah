class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        deduped = set()
        for n in nums:
            if n in deduped:
                return n
            deduped.add(n)
        