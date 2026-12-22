"""
This problem was extracted on 2026-12-22 07:34 (UTC+0) from LeetCode at https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/.
You can check the full problem description there.
Problem Title:
    Minimum Deletions for At Most K Distinct Characters
Difficulty:
    Easy
Tags:
    Hash Table, String, Greedy, Sorting, Counting
"""

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: s = "abc", k = 2  |  Expected Output: 1
    inputs1 = {'s': 'abc', 'k': 2}
    print(f'Test 1 Result:', solution.minDeletion(**inputs1), ' | Expected:', 1)

    # Example Input: s = "aabb", k = 2  |  Expected Output: 0
    inputs2 = {'s': 'aabb', 'k': 2}
    print(f'Test 2 Result:', solution.minDeletion(**inputs2), ' | Expected:', 0)

    # Example Input: s = "yyyzz", k = 1  |  Expected Output: 2
    inputs3 = {'s': 'yyyzz', 'k': 1}
    print(f'Test 3 Result:', solution.minDeletion(**inputs3), ' | Expected:', 2)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
