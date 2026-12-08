"""
This problem was extracted on 2026-12-08 11:52 (UTC+0) from LeetCode at https://leetcode.com/problems/minimum-average-difference/.
You can check the full problem description there.
Problem Title:
    Minimum Average Difference
Difficulty:
    Medium
Tags:
    Array, Prefix Sum
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: nums = [2,5,3,9,5,3]  |  Expected Output: 3
    inputs1 = {'nums': [2, 5, 3, 9, 5, 3]}
    print(f'Test 1 Result:', solution.minimumAverageDifference(**inputs1), ' | Expected:', 3)

    # Example Input: nums = [0]  |  Expected Output: 0
    inputs2 = {'nums': [0]}
    print(f'Test 2 Result:', solution.minimumAverageDifference(**inputs2), ' | Expected:', 0)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
