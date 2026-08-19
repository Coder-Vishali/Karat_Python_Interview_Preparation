'''
You are given an array of transaction time intervals where intervals[i] = [start_i, end_i] represents the start and end times of a transaction block. Some of these transactions overlap.

Your task: Write a Python function merge_intervals(intervals) that merges all overlapping intervals, and returns an array of the non-overlapping intervals that cover all the input intervals in sorted order.

Example:

Input: intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

Output: [[1, 6], [8, 10], [15, 18]] (since [1, 3] and [2, 6] overlap, they merge into [1, 6]).
'''

intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

def merge_intervals(intervals):
    # handle the edge case for empty input
    if not intervals:
        return []
    # 2. sort the intervals by their start time
    # Python sorts lists of lists by the first element by default
    intervals.sort(key=lambda x:x[0])
    
    # Initialize our merged list with the first interval
    merged = [intervals[0]]
    
    # 3. Iterate through rest of the intervals
    for current in intervals[1:]:
        # Get the last interval we successfully merged
        previous = merged[-1]
        
        # Check if the current start time lies within the previous interval
        if current[0]< previous[1]:
            # There is an overlap! update the end time to the maximum seen so far
            previous[1]=max(previous[1], current[1])
        else:
             # no overlap, so we can safely add this new interval to our list
            merged.append(current)
            
    return merged
            
        
print(merge_intervals(intervals))

'''
Time Complexity: $O(n \log n)$ where $n$ is the number of intervals. This is entirely dominated by the initial .sort() step. The subsequent linear scan takes only $O(n)$ time.Space Complexity: $O(n)$ if we count the space needed to store the output list, or $O(\log n)$ for the space used internally by Python's Timsort algorithm if we modify the input in-place.
'''
    