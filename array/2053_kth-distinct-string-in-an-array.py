"""
This problem was extracted on 2026-12-30 07:55 (UTC+0) from LeetCode at https://leetcode.com/problems/kth-distinct-string-in-an-array/.
You can check the full problem description there.
Problem Title:
    Kth Distinct String in an Array
Difficulty:
    Easy
Tags:
    Array, Hash Table, String, Counting
"""

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: arr = ["d","b","c","b","c","a"], k = 2  |  Expected Output: "a"
    inputs1 = {'arr': ['d', 'b', 'c', 'b', 'c', 'a'], 'k': 2}
    print(f'Test 1 Result:', solution.kthDistinct(**inputs1), ' | Expected:', 'a')

    # Example Input: arr = ["aaa","aa","a"], k = 1  |  Expected Output: "aaa"
    inputs2 = {'arr': ['aaa', 'aa', 'a'], 'k': 1}
    print(f'Test 2 Result:', solution.kthDistinct(**inputs2), ' | Expected:', 'aaa')

    # Example Input: arr = ["a","b","a"], k = 3  |  Expected Output: ""
    inputs3 = {'arr': ['a', 'b', 'a'], 'k': 3}
    print(f'Test 3 Result:', solution.kthDistinct(**inputs3), ' | Expected:', '')

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
