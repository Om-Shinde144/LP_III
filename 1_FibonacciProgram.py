import time

# Non-Recursive (Iterative) Approach
def fibonacci_iterative(n):
    if n <= 1:
        return n  # O(1)

    prev, curr = 0, 1  # O(1)
    for _ in range(2, n + 1):  # Loop → O(n)
        nxt = prev + curr  # O(1)
        prev, curr = curr, nxt  # O(1)
    return curr  # O(1)
    # Overall: O(n)

# Recursive Approach
def fibonacci_recursive(n):
    if n <= 1:
        return n  # O(1)
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)  # O(2^n)

# Print Fibonacci Series (Iterative)
def print_fibonacci_series(n):
    a, b = 0, 1  # O(1)
    print("Fibonacci Series:", end=" ")  # O(1)
    for _ in range(n):  # Loop → O(n)
        print(a, end=" ")  # O(1)
        a, b = b, a + b  # O(1)
    print()  # O(1)
    # Total → O(n)

def main():
    n = int(input("Enter the number of terms (n): "))

    print("\n=== FIBONACCI ANALYSIS ===\n")

    # Print Fibonacci Series
    print_fibonacci_series(n)

    # Iterative Approach
    start_time = time.perf_counter_ns()
    result_iterative = fibonacci_iterative(n - 1)
    end_time = time.perf_counter_ns()
    print("\nIterative Approach:")
    print(f"Fibonacci({n}) = {result_iterative}")
    print(f"Time: {end_time - start_time} ns")
    print("Time Complexity: O(n)")
    print("Space Complexity: O(1)\n")

    # Recursive Approach
    start_time = time.perf_counter_ns()
    result_recursive = fibonacci_recursive(n - 1)
    end_time = time.perf_counter_ns()
    print("Recursive Approach:")
    print(f"Fibonacci({n}) = {result_recursive}")
    print(f"Time: {end_time - start_time} ns")
    print("Time Complexity: O(2^n)")
    print("Space Complexity: O(n) - recursion stack")

if __name__ == "__main__":
    main()

"""
LOOP-LEVEL COMPLEXITY SUMMARY:
-------------------------------
1. print_fibonacci_series():
   - for loop → O(n)
   - Each iteration → O(1)
   - Total → O(n)

2. fibonacci_iterative():
   - for loop → O(n)
   - Each iteration → O(1)
   - Total → O(n)

3. fibonacci_recursive():
   - Each call spawns 2 calls → O(2^n)
   - Total → O(2^n)

CONCLUSION:
------------
Iterative → O(n) time, O(1) space
Recursive → O(2^n) time, O(n) space
"""
