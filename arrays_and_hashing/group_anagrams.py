class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        Groups words that share the same sorted letters.

        Time Complexity:
        O(n * k log k), n words of length up to k.

        Space Complexity:
        O(n * k)
        """
        grupos = {}

        for palavra in strs:
            assinatura = "".join(sorted(palavra))

            if assinatura not in grupos:
                grupos[assinatura] = []

            grupos[assinatura].append(palavra)

        return list(grupos.values())
