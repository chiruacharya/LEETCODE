class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        # COMPLETELY OWN SOLVED
        return "".join(word1) == "".join(word2)