class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = strs[0]
        for i in range(len(prefix)):
            for j in strs:
                if i == len(j) or prefix[i] != j[i]:
                    return prefix[:i]
        return prefix