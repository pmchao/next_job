
"""
=========================================================
Program: Valid Palindrome II
Description:
    Write a Python function valid_palindrome(s) that
    determines whether a string can become a palindrome
    after removing at most ONE character.

Requirements:
    1. Ignore non-alphanumeric characters.
    2. Treat uppercase and lowercase letters equally.
    3. Allow removal of at most one character.
    4. Return True or False.

Examples:
    Input:  "abc$a"     Output: True
    Input:  "Raceacar"  Output: True
    Input:  "abc"       Output: False
    Input:  "racecar"   Output: True

Algorithm:
    Two-pointer technique

Time Complexity:  O(n)
Space Complexity: O(n)
=========================================================
"""


def valid_palindrome(s):
    """
    Check whether a string can become a palindrome
    by removing at most one character.

    Args:
        s (str): Input string

    Returns:
        bool: True if valid, otherwise False
    """

    # ---------------------------------------------------
    # Step 1: Normalize the input string
    # - Remove non-alphanumeric characters
    # - Convert all letters to lowercase
    # ---------------------------------------------------
    s = ''.join(c.lower() for c in s if c.isalnum())

    # ---------------------------------------------------
    # Step 2: Helper function
    # Check whether a substring is a palindrome
    # using two pointers.
    # ---------------------------------------------------
    def is_palindrome(left, right):

        while left < right:

            # If characters differ, it is not a palindrome
            if s[left] != s[right]:
                return False

            # Move pointers toward the center
            left += 1
            right -= 1

        return True

    # ---------------------------------------------------
    # Step 3: Initialize two pointers
    # ---------------------------------------------------
    left = 0
    right = len(s) - 1

    # ---------------------------------------------------
    # Step 4: Compare characters from both ends
    # ---------------------------------------------------
    while left < right:

        # If characters do not match,
        # attempt to remove ONE character
        if s[left] != s[right]:

            # Option 1: Skip the left character
            # Option 2: Skip the right character
            return (
                is_palindrome(left + 1, right)
                or is_palindrome(left, right - 1)
            )

        # Characters match, move inward
        left += 1
        right -= 1

    # ---------------------------------------------------
    # Step 5: All characters matched
    # No removal was necessary
    # ---------------------------------------------------
    return True


def main():
    """
    Execute test cases and display results.
    """

    # Test inputs
    test_cases = [
        "abc$a",
        "Raceacar",
        "abc",
        "racecar",
        "abca",
        "deeee"
    ]

    # Run each test case
    for s in test_cases:
        result = valid_palindrome(s)
        print(f"Input: {s:12} Result: {result}")


# -------------------------------------------------------
# Program entry point
# -------------------------------------------------------
if __name__ == "__main__":
    main()
