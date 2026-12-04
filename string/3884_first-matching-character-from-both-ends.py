"""
This problem was extracted on 2026-12-04 02:00 (UTC+0) from LeetCode at https://leetcode.com/problems/first-matching-character-from-both-ends/.
You can check the full problem description there.
Problem Title:
    First Matching Character From Both Ends
Difficulty:
    Easy
Tags:
    Two Pointers, String
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()
    print("Running the examples extracted from the problem statement:")
    print("-" * 40)
    # Example Input: s = "abcacbd"  |  Expected Output: 1
    inputs1 = {'s': 'abcacbd'}
    print(f'Test 1 Result:', solution.firstMatchingIndex(**inputs1), ' | Expected:', 1)

    # Example Input: s = "abc"  |  Expected Output: 1
    inputs2 = {'s': 'abc'}
    print(f'Test 2 Result:', solution.firstMatchingIndex(**inputs2), ' | Expected:', 1)

    # Example Input: s = "abcdab"  |  Expected Output: -1
    inputs3 = {'s': 'abcdab'}
    print(f'Test 3 Result:', solution.firstMatchingIndex(**inputs3), ' | Expected:', -1)

"""
Notes:
    - Type your approach, insights and learnings here.
"""
# Add a line reading "# Solved" below when you finish the solution.
