"""
This problem was extracted on 2026-12-26 07:17 (UTC+0) from LeetCode at https://leetcode.com/problems/toggle-light-bulbs/.
You can check the full problem description there.
Problem Title:
    Toggle Light Bulbs
Difficulty:
    Easy
Tags:
    Array, Hash Table, Sorting, Simulation
"""

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: bulbs = [10,30,20,10]  |  Expected Output: [20,30]
    inputs1 = {'bulbs': [10, 30, 20, 10]}
    print(f'Test 1 Result:', solution.toggleLightBulbs(**inputs1), ' | Expected:', [20, 30])

    # Example Input: bulbs = [100,100]  |  Expected Output: []
    inputs2 = {'bulbs': [100, 100]}
    print(f'Test 2 Result:', solution.toggleLightBulbs(**inputs2), ' | Expected:', [])

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
