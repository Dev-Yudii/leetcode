"""
This problem was extracted on 2026-12-01 17:25 (UTC+0) from LeetCode at https://leetcode.com/problems/ugly-number-iii/.
You can check the full problem description there.
Problem Title:
    Ugly Number III
Difficulty:
    Medium
Tags:
    Math, Binary Search, Combinatorics, Number Theory, Least Common Multiple, Euclidean Algorithm, Greatest Common Divisor, Inclusion-Exclusion Principle
"""

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: n = 3, a = 2, b = 3, c = 5  |  Expected Output: 4
    inputs1 = {'n': 3, 'a': 2, 'b': 3, 'c': 5}
    print(f'Test 1 Result:', solution.nthUglyNumber(**inputs1), ' | Expected:', 4)

    # Example Input: n = 4, a = 2, b = 3, c = 4  |  Expected Output: 6
    inputs2 = {'n': 4, 'a': 2, 'b': 3, 'c': 4}
    print(f'Test 2 Result:', solution.nthUglyNumber(**inputs2), ' | Expected:', 6)

    # Example Input: n = 5, a = 2, b = 11, c = 13  |  Expected Output: 10
    inputs3 = {'n': 5, 'a': 2, 'b': 11, 'c': 13}
    print(f'Test 3 Result:', solution.nthUglyNumber(**inputs3), ' | Expected:', 10)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
