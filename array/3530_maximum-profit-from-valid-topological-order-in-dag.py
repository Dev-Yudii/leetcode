"""
This problem was extracted on 2026-12-29 08:21 (UTC+0) from LeetCode at https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/.
You can check the full problem description there.
Problem Title:
    Maximum Profit from Valid Topological Order in DAG
Difficulty:
    Hard
Tags:
    Array, Dynamic Programming, Bit Manipulation, Graph Theory, Topological Sort, Bitmask
"""

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: n = 2, edges = [[0,1]], score = [2,3]  |  Expected Output: 8
    inputs1 = {'n': 2, 'edges': [[0, 1]], 'score': [2, 3]}
    print(f'Test 1 Result:', solution.maxProfit(**inputs1), ' | Expected:', 8)

    # Example Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]  |  Expected Output: 25
    inputs2 = {'n': 3, 'edges': [[0, 1], [0, 2]], 'score': [1, 6, 3]}
    print(f'Test 2 Result:', solution.maxProfit(**inputs2), ' | Expected:', 25)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
