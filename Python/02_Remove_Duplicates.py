"""
Remove Duplicates - Remove duplicate characters from a string using a loop.

Given a string, iterate through each character and build a new string
containing only the first occurrence of each character.

Example:
  "programming" → "progamin"
  "hello world" → "helo wrd"
"""


def remove_duplicates(input_string: str) -> str:
    """
    Remove duplicate characters from a string using a for loop.

    Only the first occurrence of each character is kept.
    The operation is case-sensitive ('A' ≠ 'a').

    Parameters
    ----------
    input_string : str
        The original string that may contain duplicates.

    Returns
    -------
    str
        A new string with duplicates removed.
    """
    result = ""                        # empty result string

    for char in input_string:          # loop through every character
        if char not in result:         # check if character already exists
            result += char             # if not, append it

    return result


# ---- Main Execution ----
if __name__ == "__main__":
    # Test with example inputs
    test_strings = [
        "programming",
        "hello world",
        "aabbccdd",
        "abcabc",
        "Python is awesome",
        "",
        "aaa",
        "abcdefg",
    ]

    print("=" * 55)
    print("  Remove Duplicate Characters from a String")
    print("=" * 55)

    for s in test_strings:
        unique = remove_duplicates(s)
        print(f'  "{s}"')
        print(f'    → "{unique}"')
        print()

    print("=" * 55)

    # Interactive mode
    print("Enter a string (or 'q' to quit):")
    while True:
        user_input = input(">>> ").strip()
        if user_input.lower() == 'q':
            print("Goodbye!")
            break
        result = remove_duplicates(user_input)
        print(f'    Result: "{result}"')
