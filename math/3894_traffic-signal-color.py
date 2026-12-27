"""
This problem was extracted on 2026-12-27 07:16 (UTC+0) from LeetCode at https://leetcode.com/problems/traffic-signal-color/.
You can check the full problem description there.
Problem Title:
    Traffic Signal Color
Difficulty:
    Easy
Tags:
    Math, String, Simulation
"""

class Solution:
    def trafficSignal(self, timer: int) -> str:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: timer = 60  |  Expected Output: "Red"
    inputs1 = {'timer': 60}
    print(f'Test 1 Result:', solution.trafficSignal(**inputs1), ' | Expected:', 'Red')

    # Example Input: timer = 5  |  Expected Output: "Invalid"
    inputs2 = {'timer': 5}
    print(f'Test 2 Result:', solution.trafficSignal(**inputs2), ' | Expected:', 'Invalid')

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
