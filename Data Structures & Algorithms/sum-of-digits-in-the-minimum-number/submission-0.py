class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        low = min(nums)
        total = 0

        for digit in str(low):
            total += int(digit)

        return 1 if total % 2 == 0 else 0