import time

# Item class
class Item:
    def __init__(self, weight, value):
        self.weight = weight
        self.value = value
        self.ratio = value / weight  # O(1)

    def __str__(self):
        return f"Weight: {self.weight}, Value: {self.value}, Ratio: {self.ratio:.2f}"  # O(1)


# Solve Fractional Knapsack using Greedy Method
def fractional_knapsack(items, capacity):
    # Sorting by value/weight ratio → O(n log n)
    items.sort(key=lambda x: x.ratio, reverse=True)  # O(n log n)

    total_value = 0.0
    remaining_capacity = capacity

    print("\n=== GREEDY SELECTION PROCESS ===")

    # Loop through all items → O(n)
    for i, item in enumerate(items):
        if remaining_capacity == 0:
            break  # O(1)

        if item.weight <= remaining_capacity:  # O(1)
            total_value += item.value  # O(1)
            remaining_capacity -= item.weight  # O(1)
            print(f"Item {i + 1}: Take FULL (Weight: {item.weight}, Value: {item.value})")  # O(1)
        else:
            fraction = remaining_capacity / item.weight  # O(1)
            total_value += item.value * fraction  # O(1)
            print(f"Item {i + 1}: Take {fraction * 100:.2f}% (Weight: {remaining_capacity}, "
                  f"Value: {item.value * fraction:.2f})")  # O(1)
            remaining_capacity = 0  # O(1)

    # Total loop complexity → O(n)
    return total_value  # O(1)


def main():
    print("=== FRACTIONAL KNAPSACK PROBLEM ===\n")

    n = int(input("Enter number of items: "))  # O(1)

    weights = list(map(int, input("Enter weights (space separated): ").split()))  # O(n)
    values = list(map(int, input("Enter values (space separated): ").split()))  # O(n)

    capacity = int(input("Enter Knapsack Capacity: "))  # O(1)

    # Create items → O(n)
    items = [Item(weights[i], values[i]) for i in range(n)]  # O(n)

    # Print items before sorting → O(n)
    print("\nItems (Before Sorting):")
    for i, item in enumerate(items):  # O(n)
        print(f"Item {i + 1}: {item}")  # O(1)

    # Clone list for display → O(n)
    sorted_items = items.copy()  # O(n)

    # Sort by ratio (descending) → O(n log n)
    sorted_items.sort(key=lambda x: x.ratio, reverse=True)  # O(n log n)

    # Print sorted items → O(n)
    print("\nItems (After Sorting by Ratio):")
    for i, item in enumerate(sorted_items):  # O(n)
        print(f"Item {i + 1}: {item}")  # O(1)

    # Measure time → O(1)
    start_time = time.perf_counter_ns()

    # Fractional Knapsack function → O(n log n)
    max_value = fractional_knapsack(items, capacity)

    end_time = time.perf_counter_ns()

    # Final results → O(1)
    print("\n=== RESULT ===")
    print(f"Maximum Value in Knapsack: {max_value:.2f}")
    print(f"Execution Time: {end_time - start_time} ns")

    # Print complexity analysis → O(1)
    print("\n=== COMPLEXITY ANALYSIS ===")
    print("Time Complexity: O(n log n)")
    print("  - Sorting items: O(n log n)")
    print("  - Selecting items: O(n)")
    print("Space Complexity: O(1)")


if __name__ == "__main__":
    main()


"""
Enter number of items: 3
Enter weights (space separated): 10 20 30
Enter values (space separated): 60 100 120
Enter Knapsack Capacity: 50

LOOP-LEVEL TIME COMPLEXITY SUMMARY:
-----------------------------------
1. Input reading loops:
   - Reading weights: O(n)
   - Reading values: O(n)
   - Creating items: O(n)

2. Sorting:
   - sort(): O(n log n)

3. Printing items:
   - Before and after sorting: O(n)

4. Fractional Knapsack loop:
   - Selecting items: O(n)

TOTAL TIME COMPLEXITY:
----------------------
O(n log n)  → dominated by sorting step

SPACE COMPLEXITY:
-----------------
O(1) auxiliary (excluding input arrays and items list)

GREEDY STRATEGY:
----------------
- Sort items by value/weight ratio in descending order.
- Pick items fully until the knapsack is nearly full.
- Take fraction of next item to fill capacity optimally.
"""
