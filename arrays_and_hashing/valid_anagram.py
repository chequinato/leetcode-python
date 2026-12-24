class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Counts the characters of each string and compares the counts.

        Time Complexity:
        O(n)

        Space Complexity:
        O(k), where k is the number of distinct characters.
        """
        if len(s) != len(t):
            return False

        count_s: dict[str, int] = {}
        count_t: dict[str, int] = {}

        for char in s:
            if char in count_s:
                count_s[char] += 1
            else:
                count_s[char] = 1

        for char in t:
            if char in count_t:
                count_t[char] += 1
            else:
                count_t[char] = 1

        return count_s == count_t
