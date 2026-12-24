class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Keeps only letters and digits, then compares with the reversed text.

        Time Complexity:
        O(n)

        Space Complexity:
        O(n)
        """
        texto = ""

        for letra in s:
            if letra.isalnum():
                texto += letra.lower()

        return texto == texto[::-1]
