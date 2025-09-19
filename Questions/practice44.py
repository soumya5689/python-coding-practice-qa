class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]

        for i in range(1, len(strs)):
            while not strs[i].starswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
