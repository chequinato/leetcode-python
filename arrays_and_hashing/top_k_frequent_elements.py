class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """
        Counts each number and sorts the numbers by their count.

        Time Complexity:
        O(n log n)

        Space Complexity:
        O(n)
        """
        contagem = {}

        for numero in nums:
            contagem[numero] = contagem.get(numero, 0) + 1

        ordenados = sorted(contagem, key=contagem.get, reverse=True)

        return ordenados[:k]
