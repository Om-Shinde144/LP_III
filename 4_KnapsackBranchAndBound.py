import heapq
import time

# Node class to represent state in tree
class Node:
    def __init__(self, level, profit, weight, items):
        self.level = level
        self.profit = profit
        self.weight = weight
        self.items = list(items)  # copy of included item indices
        self.bound = 0.0

    # For max-heap simulation in Python's min-heap (using negative bound)
    def __lt__(self, other):
        return self.bound > other.bound  # reverse order for max-heap


# Calculate upper bound for the node
def calculate_bound(node, n, capacity, weights, values):
    if node.weight >= capacity:
        return 0  # overweight → invalid

    bound = node.profit
    total_weight = node.weight
    level = node.level + 1

    # Add full items while possible → O(n)
    while level < n and total_weight + weights[level] <= capacity:
        total_weight += weights[level]
        bound += values[level]
        level += 1

    # Add fraction of next item if possible → O(1)
    if level < n:
        bound += (capacity - total_weight) * (values[level] / weights[level])

    return bound


# Branch and Bound algorithm for 0/1 Knapsack
def knapsack_branch_and_bound(weights, values, capacity):
    n = len(weights)
    pq = []  # priority queue (max-heap using negative bound)

    # Root node (no item included)
    root = Node(-1, 0, 0, [])
    root.bound = calculate_bound(root, n, capacity, weights, values)
    heapq.heappush(pq, root)

    max_profit = 0
    best_items = []

    # Explore nodes → O(2^n) worst case
    while pq:
        current = heapq.heappop(pq)

        # Prune if bound not better
        if current.bound <= max_profit:
            continue

        next_level = current.level + 1
        if next_level >= n:
            continue

        # 1️⃣ Include the next item
        include_items = list(current.items)
        include_items.append(next_level)
        include = Node(next_level,
                       current.profit + values[next_level],
                       current.weight + weights[next_level],
                       include_items)

        # Update max profit if feasible
        if include.weight <= capacity and include.profit > max_profit:
            max_profit = include.profit
            best_items = include.items

        include.bound = calculate_bound(include, n, capacity, weights, values)
        if include.bound > max_profit:
            heapq.heappush(pq, include)

        # 2️⃣ Exclude the next item
        exclude = Node(next_level,
                       current.profit,
                       current.weight,
                       current.items)
        exclude.bound = calculate_bound(exclude, n, capacity, weights, values)
        if exclude.bound > max_profit:
            heapq.heappush(pq, exclude)

    # Print results
    print("\nMaximum Value:", max_profit)
    print("Selected Items (Branch and Bound):")
    for idx in best_items:
        print(f"Item {idx + 1} (Weight: {weights[idx]}, Value: {values[idx]})")


def main():
    print("=== 0/1 KNAPSACK (Branch and Bound with Selected Items) ===\n")

    n = int(input("Enter number of items: "))
    weights = list(map(int, input("Enter weights (space-separated): ").split()))
    values = list(map(int, input("Enter values (space-separated): ").split()))
    capacity = int(input("Enter Knapsack Capacity: "))

    start_time = time.time_ns()
    knapsack_branch_and_bound(weights, values, capacity)
    end_time = time.time_ns()

    print("\nExecution Time:", end_time - start_time, "ns")

    print("\n=== COMPLEXITY ANALYSIS ===")
    print("Time Complexity (Worst Case): O(2^n)")
    print("  - Each node may branch into include/exclude paths")
    print("  - Bound calculation per node: O(n)")
    print("Space Complexity: O(n) for priority queue and recursion depth")


if __name__ == "__main__":
    main()


"""
---------------------------------------------------
LOOP-LEVEL TIME COMPLEXITY SUMMARY:
---------------------------------------------------
1. Input reading → O(n)
2. Bound calculation (while loop) → O(n)
3. Priority queue operations:
   - Each node expanded up to 2^n in worst case
   - Each add/poll operation → O(log n)
4. Total worst case → O(2^n * n)
5. Space → O(n)
---------------------------------------------------

Enter number of items: 4
Enter weights (space-separated): 2 3 4 5
Enter values (space-separated): 3 4 5 6
Enter Knapsack Capacity: 5
"""
