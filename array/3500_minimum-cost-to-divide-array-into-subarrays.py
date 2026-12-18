"""
This problem was extracted on 2026-12-18 06:36 (UTC+0) from LeetCode at https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/.
You can check the full problem description there.
Problem Title:
    Minimum Cost to Divide Array Into Subarrays
Difficulty:
    Hard
Tags:
    Array, Dynamic Programming, Prefix Sum, Li Chao Tree
"""

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: nums = [3,1,4], cost = [4,6,6], k = 1  |  Expected Output: 110
    inputs1 = {'nums': [3, 1, 4], 'cost': [4, 6, 6], 'k': 1}
    print(f'Test 1 Result:', solution.minimumCost(**inputs1), ' | Expected:', 110)

    # Example Input: nums = [4,8,5,1,14,2,2,12,1], cost = [7,2,8,4,2,2,1,1,2], k = 7  |  Expected Output: 985
    inputs2 = {'nums': [4, 8, 5, 1, 14, 2, 2, 12, 1], 'cost': [7, 2, 8, 4, 2, 2, 1, 1, 2], 'k': 7}
    print(f'Test 2 Result:', solution.minimumCost(**inputs2), ' | Expected:', 985)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
