#by map
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp={}
        for i in range(len(nums)):
            if nums[i] in temp:
                return True
            temp[nums[i]]=i
        return False

#by set
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for i in range(len(nums)):
            if nums[i] in s:
                return True
            s.add(nums[i])
        return False
        