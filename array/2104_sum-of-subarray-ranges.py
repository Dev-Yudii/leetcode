"""
This problem was extracted on 2026-12-20 06:21 (UTC+0) from LeetCode at https://leetcode.com/problems/sum-of-subarray-ranges/.
You can check the full problem description there.
Problem Title:
    Sum of Subarray Ranges
Difficulty:
    Medium
Tags:
    Array, Stack, Monotonic Stack
"""

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: nums = [1,2,3]  |  Expected Output: 4
    inputs1 = {'nums': [1, 2, 3]}
    print(f'Test 1 Result:', solution.subArrayRanges(**inputs1), ' | Expected:', 4)

    # Example Input: nums = [1,3,3]  |  Expected Output: 4
    inputs2 = {'nums': [1, 3, 3]}
    print(f'Test 2 Result:', solution.subArrayRanges(**inputs2), ' | Expected:', 4)

    # Example Input: nums = [4,-2,-3,4,1]  |  Expected Output: 59
    inputs3 = {'nums': [4, -2, -3, 4, 1]}
    print(f'Test 3 Result:', solution.subArrayRanges(**inputs3), ' | Expected:', 59)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
