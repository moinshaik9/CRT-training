'''You are given two strings word1 and word2. Merge the strings by adding letters in alternating order, starting with word1. If a string is longer than the other, append the additional letters onto the end of the merged string.

Return the merged string.'''
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        result = ""

        while i < len(word1) and j < len(word2):
            result += word1[i]
            result += word2[j]
            i += 1
            j += 1

        # Append remaining characters from word1, if any
        while i < len(word1):
            result += word1[i]
            i += 1

        # Append remaining characters from word2, if any
        while j < len(word2):
            result += word2[j]
            j += 1

        return result
        
