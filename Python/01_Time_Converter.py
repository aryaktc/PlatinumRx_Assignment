"""
Time Converter - Convert minutes to human-readable format.

Given a number of minutes, converts it into a string like:
  130 → "2 hrs 10 minutes"
  110 → "1 hr 50 minutes"
   60 → "1 hr 0 minutes"
   45 → "0 hrs 45 minutes"
"""


def convert_minutes(total_minutes: int) -> str:
    """
    Convert an integer number of minutes into a human-readable
    string with hours and minutes.

    Parameters
    ----------
    total_minutes : int
        The total number of minutes (must be >= 0).

    Returns
    -------
    str
        A formatted string, e.g. "2 hrs 10 minutes".
    """
    if total_minutes < 0:
        return "Invalid input: minutes cannot be negative"

    hours = total_minutes // 60          # integer division
    remaining_minutes = total_minutes % 60  # modulo for remainder

    # Handle singular vs. plural for "hr/hrs"
    hour_label = "hr" if hours == 1 else "hrs"
    # Handle singular vs. plural for "minute/minutes"
    minute_label = "minute" if remaining_minutes == 1 else "minutes"

    return f"{hours} {hour_label} {remaining_minutes} {minute_label}"


# ---- Main Execution ----
if __name__ == "__main__":
    # Test with example inputs
    test_values = [130, 110, 60, 45, 0, 1, 61, 1440]

    print("=" * 45)
    print("  Minutes-to-Human-Readable Converter")
    print("=" * 45)

    for minutes in test_values:
        result = convert_minutes(minutes)
        print(f"  {minutes:>5} minutes  →  {result}")

    print("=" * 45)

    # Interactive mode
    print("\nEnter a number of minutes (or 'q' to quit):")
    while True:
        user_input = input(">>> ").strip()
        if user_input.lower() == 'q':
            print("Goodbye!")
            break
        try:
            mins = int(user_input)
            print(f"    Result: {convert_minutes(mins)}")
        except ValueError:
            print("    Please enter a valid integer or 'q' to quit.")
