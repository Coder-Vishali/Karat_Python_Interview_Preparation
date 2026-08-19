'''
questions focus on Data Aggregation, Stream Processing, or System State Tracking.

The Problem: Top K Frequent Transactions (LRU/Frequency Cache)

In a banking backend, you often need to track the most frequent activities or heavy hitters in real time

(e.g., tracking the top $K$ most active merchant IDs over a stream of transactions to detect anomalous behavior or
optimize caches).

Problem Statement:G
iven a non-empty list of strings merchant_ids and an integer k, return the k most frequent elements.
Your answer should be sorted by frequency from highest to lowest. 

If two elements have the same frequency, the element with the lower alphabetical order should come first.

Example:Input: merchant_ids = ["starbucks", "walmart", "starbucks", "amazon", "walmart", "starbucks"], 
k = 2

Output: ["starbucks", "walmart"](Explanation: "starbucks" appears 3 times, "walmart" appears 2 times, "amazon" appears 1 time).How to Approach This (Citi-Style Expectations)When an interviewer hands you this, they are testing two things:Frequency Tracking: Can you efficiently count elements?Top-K Selection: How efficiently can you extract the top $K$?A naive approach is to count everything, put it in a list, and sort the whole list. That takes $O(n \log n)$ time. However, in a production system handling millions of logs or transactions, sorting everything is a bottleneck. We can do better using a Heap (Priority Queue).Let's walk through the optimal strategy step-by-step:1.Count Frequencies:Linear Time.Use a hash map (like Python's collections.Counter) to count the occurrences of each merchant ID in a single pass. This takes $O(n)$ time.2.Maintain a Min-Heap:Logarithmic Scale.Push elements into a Min-Heap. By keeping the heap size strictly limited to k, inserting elements takes only $O(\log k)$ time instead of sorting the whole dataset.3.Extract and Format:Result Generation.Pop the elements out of the heap. Because it's a min-heap, it gives you the smallest values first, so we reverse the final list to get the descending order requested.The Python ImplementationPython's heapq module is perfect for this. We can customize the heap elements as a tuple (-frequency, merchant_id) to elegantly handle both the descending frequency requirement and the alphabetical fallback.
'''

import collections
import heapq

def top_k_frequent_merchants(merchant_ids, k):
    # Step 1: Count frequencies using a Hash Map
    # e.g., {"starbucks": 3, "walmart": 2, "amazon": 1}
    counts = collections.Counter(merchant_ids)
    print("counts", counts)
    
    # Step 2: Build a heap of elements
    # We want high frequency first, then alphabetical order.
    # We store (-frequency, merchant_id) because Python's heapq is a min-heap.
    # A higher frequency becomes a lower negative number, pushing it to the top.
    heap = []
    for merchant, freq in counts.items():
        heapq.heappush(heap, (-freq, merchant))
        
    print("heap", heap)
        
    # Step 3: Extract the top K elements
    result = []
    for _ in range(k):
        # heapq.heappop gives the smallest tuple element
        freq, merchant = heapq.heappop(heap)
        result.append(merchant)
        
    return result

# Test Drive
merchants = ["starbucks", "walmart", "starbucks", "amazon", "walmart", "starbucks"]
print(top_k_frequent_merchants(merchants, k=2))
# Output: ['starbucks', 'walmart']

'''
Complexity BreakdownTime Complexity: $O(n + m \log k)$, where $n$ is the total number of transactions and $m$ is the number of unique merchants. Building the frequency map takes $O(n)$. Pushing $m$ items into a heap of max size $k$ takes $O(m \log k)$. This is significantly faster than $O(n \log n)$ when $k$ is small!Space Complexity: $O(m)$ to store the unique merchants in the frequency map.
'''