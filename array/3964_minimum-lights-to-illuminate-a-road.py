"""
This problem was extracted on 2026-12-28 08:07 (UTC+0) from LeetCode at https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/.
You can check the full problem description there.
Problem Title:
    Minimum Lights to Illuminate a Road
Difficulty:
    Medium
Tags:
    Array, Prefix Sum
"""

class Solution:
    def minLights(self, lights: list[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: lights = [0,0,0,0]  |  Expected Output: 2
    inputs1 = {'lights': [0, 0, 0, 0]}
    print(f'Test 1 Result:', solution.minLights(**inputs1), ' | Expected:', 2)

    # Example Input: lights = [0,0,0,2,0]  |  Expected Output: 1
    inputs2 = {'lights': [0, 0, 0, 2, 0]}
    print(f'Test 2 Result:', solution.minLights(**inputs2), ' | Expected:', 1)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
