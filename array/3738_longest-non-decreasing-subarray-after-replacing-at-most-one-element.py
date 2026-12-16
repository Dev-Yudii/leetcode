"""
This problem was extracted on 2026-12-16 12:25 (UTC+0) from LeetCode at https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/.
You can check the full problem description there.
Problem Title:
    Longest Non-Decreasing Subarray After Replacing at Most One Element
Difficulty:
    Medium
Tags:
    Array, Dynamic Programming
"""

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: nums = [1,2,3,1,2]  |  Expected Output: 4
    inputs1 = {'nums': [1, 2, 3, 1, 2]}
    print(f'Test 1 Result:', solution.longestSubarray(**inputs1), ' | Expected:', 4)

    # Example Input: nums = [2,2,2,2,2]  |  Expected Output: 5
    inputs2 = {'nums': [2, 2, 2, 2, 2]}
    print(f'Test 2 Result:', solution.longestSubarray(**inputs2), ' | Expected:', 5)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
