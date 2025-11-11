import heapq
import time

# Node class for Huffman Tree
class Node:
    def __init__(self, ch, freq, left=None, right=None):
        self.ch = ch          # Character
        self.freq = freq      # Frequency
        self.left = left      # Left child
        self.right = right    # Right child

    # For priority queue comparison (based on frequency)
    def __lt__(self, other):
        return self.freq < other.freq


# Build Huffman Tree using Greedy Strategy
def build_huffman_tree(freq_map):
    pq = []
    
    # Add all characters to priority queue → O(n log n)
    for ch, freq in freq_map.items():
        heapq.heappush(pq, Node(ch, freq))
    
    # Combine two minimum-frequency nodes repeatedly → O(n log n)
    while len(pq) > 1:
        left = heapq.heappop(pq)
        right = heapq.heappop(pq)
        parent = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(pq, parent)
    
    return heapq.heappop(pq)  # Root node
    # Total → O(n log n)


# Generate Huffman Codes using DFS
def generate_codes(root, code, huffman_codes):
    if root is None:
        return
    
    # Leaf node → store code
    if root.left is None and root.right is None:
        huffman_codes[root.ch] = code
        return
    
    # Recursive traversal → O(n)
    generate_codes(root.left, code + "0", huffman_codes)
    generate_codes(root.right, code + "1", huffman_codes)


# Encode string using generated Huffman codes
def encode(text, huffman_codes):
    encoded = []
    # Loop through each character → O(n)
    for ch in text:
        encoded.append(huffman_codes[ch])
    return ''.join(encoded)
    # Total → O(n)


# Main driver function
def main():
    text = input("Enter text to encode: ")

    print("\n=== HUFFMAN ENCODING ===\n")
    print("Original Text:", text)
    print("Length:", len(text), "characters\n")

    # Step 1: Calculate frequency → O(n)
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    # Step 2: Display frequencies → O(n)
    print("Character Frequencies:")
    for ch, freq in freq_map.items():
        print(f"'{ch}': {freq}")

    start_time = time.time_ns()

    # Step 3: Build Huffman Tree → O(n log n)
    root = build_huffman_tree(freq_map)

    # Step 4: Generate Huffman Codes → O(n)
    huffman_codes = {}
    generate_codes(root, "", huffman_codes)

    # Step 5: Display codes → O(n)
    print("\nHuffman Codes:")
    for ch, code in huffman_codes.items():
        print(f"'{ch}': {code}")

    # Step 6: Encode → O(n)
    encoded_text = encode(text, huffman_codes)

    print("\nEncoded Text:", encoded_text)
    print("Encoded Length:", len(encoded_text), "bits")
    print("Compression Ratio:", round((len(text) * 8.0) / len(encoded_text), 2))

    end_time = time.time_ns()
    print("Time Taken:", end_time - start_time, "ns")

    print("\n=== COMPLEXITY ANALYSIS ===")
    print("Time Complexity: O(n log n)")
    print("  - Frequency calculation: O(n)")
    print("  - Tree construction: O(n log n)")
    print("  - Code generation: O(n)")
    print("  - Encoding: O(n)")
    print("Space Complexity: O(n)")
    print("  - Tree nodes: O(n)")
    print("  - Huffman codes map: O(n)")


if __name__ == "__main__":
    main()

"""
DETAILED LOOP-LEVEL TIME COMPLEXITY:
------------------------------------
1. Frequency calculation loop → O(n)
2. PriorityQueue insertion loop → O(n log n)
3. Tree-building loop → O(n log n)
4. Huffman code generation (recursive) → O(n)
5. Encoding loop → O(n)
6. Printing loops → O(n)

TOTAL TIME COMPLEXITY → O(n log n)
TOTAL SPACE COMPLEXITY → O(n)

GREEDY STRATEGY:
-----------------
- Always combine two smallest-frequency nodes.
- Ensures shortest possible average code length.
- Optimal prefix-free compression.

Enter text to encode: ABBCDAA
"""
