class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Uses a set to keep track of numbers already seen.

        Time Complexity:
        O(n)

        Space Complexity:
        O(n)
        """
        numbers_seen = set()

        for number in nums:
            if number in numbers_seen:
                return True

            numbers_seen.add(number)

        return False
