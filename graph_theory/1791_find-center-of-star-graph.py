"""
This problem was extracted on 2026-12-31 07:58 (UTC+0) from LeetCode at https://leetcode.com/problems/find-center-of-star-graph/.
You can check the full problem description there.
Problem Title:
    Find Center of Star Graph
Difficulty:
    Easy
Tags:
    Graph Theory
"""

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: edges = [[1,2],[2,3],[4,2]]  |  Expected Output: 2
    inputs1 = {'edges': [[1, 2], [2, 3], [4, 2]]}
    print(f'Test 1 Result:', solution.findCenter(**inputs1), ' | Expected:', 2)

    # Example Input: edges = [[1,2],[5,1],[1,3],[1,4]]  |  Expected Output: 1
    inputs2 = {'edges': [[1, 2], [5, 1], [1, 3], [1, 4]]}
    print(f'Test 2 Result:', solution.findCenter(**inputs2), ' | Expected:', 1)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
