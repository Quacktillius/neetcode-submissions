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
                x = len(nums) - rotation - idx
                if x >= 0:
                    return x
                else:
                    return abs(x) - 1
        return f
    
    def search(self, nums: List[int], target: int) -> int:
        rotation = self.findRotation(nums)
        getIdx = self.normalizeIndex(nums, rotation)

        l = 0
        r = len(nums)
        while l <= r:
            m = (l+r) // 2
            mm = getIdx(m)
            print(f'l:{l}, r:{r}, m:{m}, mm:{mm}')

            if target == nums[mm]:
                return mm
            elif target < nums[mm]:
                r = m-1
            else:
                l = m+1
        return -1