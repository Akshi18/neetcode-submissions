class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        hash_map = {}
        max_len = 0

        while right!= len(s):
            if s[right] in hash_map and hash_map[s[right]] >= left:
                left = hash_map[s[right]] + 1
            hash_map[s[right]] = right

            right += 1
            max_len = max(max_len, right - left)

        return max_len