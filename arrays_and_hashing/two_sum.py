class Solution:
    def twoSum_brute_force(self, nums: list[int], target: int) -> list[int]:
        """
        Brute force approach to find two indices whose values sum up to the target.

        Time Complexity:
        O(n²)

        Space Complexity:
        O(1)

        Args:
        nums (List[int]): List of integers.
        target (int): The target sum.

        Returns:
        list[int]: The two indices.
        """
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]

        return None

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        HashMap approach: remember the numbers already seen.

        Time Complexity:
        O(n)

        Space Complexity:
        O(n)
        """
        numbers_seen: dict[int, int] = {}

        for i, number in enumerate(nums):
            complement = target - number

            if complement in numbers_seen:
                return [numbers_seen[complement], i]

            numbers_seen[number] = i

        return None
