import sys

# Specific Python Rules for HENNGE Mission 1:
# 1. Single file including a main function.
# 2. Do not use for loops, while loops, or any list/set/dictionary comprehension.
# 3. Standard library only.
# 4. No global variables (extra point criteria).
# 5. Requirement: If X != number of integers Yn, print -1.

def main():
    """
    Main entry point. Reads all input first to satisfy the requirement
    of no output until all input is received, then processes using recursion.
    """
    try:
        # splitlines() is used to preserve the line structure required to
        # validate the X vs len(Yn) constraint for each specific test case.
        raw_data = sys.stdin.read().splitlines()
    except EOFError:
        return

    if not raw_data:
        return

    def calculate_case_sum(integers):
        """
        Calculates the sum of power of four for non-positive integers.
        Uses map and filter to comply with 'no loops' and 'no comprehensions' rules.
        """
        # Yn <= 0 are included (as the rule says 'excluding when Yn is positive').
        non_positive = filter(lambda x: x <= 0, integers)
        powers = map(lambda x: x**4, non_positive)
        return str(sum(powers))

    def process_test_cases(lines, n):
        """
        Recursive function to process N test cases.
        Consumes lines in pairs (X and Yn).
        """
        # Base case: All requested test cases have been processed.
        if n <= 0:
            return []

        # Robustness check: If the input ends prematurely but test cases
        # are still expected, we return -1 for the missing data.
        if len(lines) < 2:
            return ["-1"] + process_test_cases([], n - 1)

        x_line = lines[0].strip()
        y_line = lines[1]
        
        try:
            # Parse X (expected number of integers).
            x_expected = int(x_line)
            y_tokens = y_line.split()

            # Constraint: If X and the number of integers provided are not equal, print -1.
            if len(y_tokens) != x_expected:
                result = "-1"
            else:
                # Use map for integer conversion to avoid list comprehensions.
                y_integers = map(int, y_tokens)
                result = calculate_case_sum(y_integers)
        except ValueError:
            # Handle malformed lines that aren't valid integers.
            result = "-1"

        # Recursive step: Move to the next pair of lines and decrement N.
        return [result] + process_test_cases(lines[2:], n - 1)

    try:
        # The first line of input is N (total number of test cases).
        first_line = raw_data[0].strip()
        if not first_line:
            return
            
        num_test_cases = int(first_line)
        
        # Start recursion from the second line (index 1).
        final_results = process_test_cases(raw_data[1:], num_test_cases)
        
        # Output all results joined by newlines. No blank lines between solutions.
        if final_results:
            sys.stdout.write("\n".join(final_results) + "\n")
            
    except (ValueError, IndexError):
        # Handle cases where the initial N is missing or invalid.
        pass

if __name__ == "__main__":
    # Ensure recursion depth is sufficient for N=100 and X=100.
    sys.setrecursionlimit(2000)
    main()