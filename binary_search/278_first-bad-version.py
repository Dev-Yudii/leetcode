"""
This problem was extracted on 2027-01-01 08:20 (UTC+0) from LeetCode at https://leetcode.com/problems/first-bad-version/.
You can check the full problem description there.
Problem Title:
    First Bad Version
Difficulty:
    Easy
Tags:
    Binary Search, Interactive
"""

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: n = 5, bad = 4  |  Expected Output: 4
    inputs1 = {'n': 5, 'bad': 4}
    print(f'Test 1 Result:', solution.isBadVersion(**inputs1), ' | Expected:', 4)

    # Example Input: n = 1, bad = 1  |  Expected Output: 1
    inputs2 = {'n': 1, 'bad': 1}
    print(f'Test 2 Result:', solution.isBadVersion(**inputs2), ' | Expected:', 1)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
