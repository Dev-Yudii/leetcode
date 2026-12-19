"""
This problem was extracted on 2026-12-19 06:13 (UTC+0) from LeetCode at https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/.
You can check the full problem description there.
Problem Title:
    Check If String Is a Prefix of Array
Difficulty:
    Easy
Tags:
    Array, Two Pointers, String
"""

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]  |  Expected Output: true
    inputs1 = {'s': 'iloveleetcode', 'words': ['i', 'love', 'leetcode', 'apples']}
    print(f'Test 1 Result:', solution.isPrefixString(**inputs1), ' | Expected:', True)

    # Example Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]  |  Expected Output: false
    inputs2 = {'s': 'iloveleetcode', 'words': ['apples', 'i', 'love', 'leetcode']}
    print(f'Test 2 Result:', solution.isPrefixString(**inputs2), ' | Expected:', False)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
