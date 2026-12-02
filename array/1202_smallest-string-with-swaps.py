"""
This problem was extracted on 2026-12-02 22:45 (UTC+0) from LeetCode at https://leetcode.com/problems/smallest-string-with-swaps/.
You can check the full problem description there.
Problem Title:
    Smallest String With Swaps
Difficulty:
    Medium
Tags:
    Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting
"""

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: s = "dcab", pairs = [[0,3],[1,2]]  |  Expected Output: "bacd"
    inputs1 = {'s': 'dcab', 'pairs': [[0, 3], [1, 2]]}
    print(f'Test 1 Result:', solution.smallestStringWithSwaps(**inputs1), ' | Expected:', 'bacd')

    # Example Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]  |  Expected Output: "abcd"
    inputs2 = {'s': 'dcab', 'pairs': [[0, 3], [1, 2], [0, 2]]}
    print(f'Test 2 Result:', solution.smallestStringWithSwaps(**inputs2), ' | Expected:', 'abcd')

    # Example Input: s = "cba", pairs = [[0,1],[1,2]]  |  Expected Output: "abc"
    inputs3 = {'s': 'cba', 'pairs': [[0, 1], [1, 2]]}
    print(f'Test 3 Result:', solution.smallestStringWithSwaps(**inputs3), ' | Expected:', 'abc')

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
