"""
This problem was extracted on 2027-01-02 07:45 (UTC+0) from LeetCode at https://leetcode.com/problems/second-largest-digit-in-a-string/.
You can check the full problem description there.
Problem Title:
    Second Largest Digit in a String
Difficulty:
    Easy
Tags:
    Hash Table, String
"""

class Solution:
    def secondHighest(self, s: str) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: s = "dfa12321afd"  |  Expected Output: 2
    inputs1 = {'s': 'dfa12321afd'}
    print(f'Test 1 Result:', solution.secondHighest(**inputs1), ' | Expected:', 2)

    # Example Input: s = "abc1111"  |  Expected Output: -1
    inputs2 = {'s': 'abc1111'}
    print(f'Test 2 Result:', solution.secondHighest(**inputs2), ' | Expected:', -1)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
