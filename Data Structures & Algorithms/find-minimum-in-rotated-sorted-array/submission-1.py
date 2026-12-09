class Solution:
    def findRotation(self, nums: List[int]) -> int:
        if (nums[0] < nums[-1]):
            return 0
        l = 0
        r = len(nums) - 1
        base = nums[0]
        while l <= r:
            mid = (l+r) // 2
            # print(f'looking at: {mid}. l: {l}, r: {r}')
            if nums[mid - 1] >= nums[mid]:
                return mid
            if base > nums[mid]:
                r = mid - 1
            if base <= nums[mid]:
                l = mid + 1
        return -1
    
    def normalizeIndex(self, nums: List[int], rotation: int):
        def f(idx):
            if idx < len(nums) - rotation:
                return idx + rotation
            else:
                return len(nums) - rotation - idx
        return f

    def findMin(self, nums: List[int]) -> int:
        rotation = self.findRotation(nums)
        getIdx = self.normalizeIndex(nums, rotation)

        return nums[getIdx(0)]