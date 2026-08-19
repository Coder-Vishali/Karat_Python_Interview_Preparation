'''Challenge 3: Resource Domain Overlap (Interval Scheduling)
This problem focuses on interval merges and is highly relevant to resource locking, calendar scheduling, or detecting concurrent fraud patterns.

Problem Statement
Given a list of active sessions for different servers, where each session is represented as a list of integers [start_time, end_time], write a function that calculates the maximum number of overlapping sessions running simultaneously on the cluster at any single point in time.

Input: sessions = [[1, 5], [10, 15], [5, 12], [2, 8], [4, 7]]

Output: 3 (At times 4 and 5, sessions [1,5], [2,8], and [4,7] are all active simultaneously)

The Approach (The "Line Sweep" Algorithm)
Deconstruct Intervals into Events: Instead of looking at intervals as blocks, look at them as discrete "Start" and "End" events.

For a session [1, 5], we create two events: (1, +1) (a session started) and (5, -1) (a session ended).

Sort the Events: Sort the events chronologically.

Edge case: If a start and end event occur at the exact same time, sort the "End" event (-1) before the "Start" event (+1) to prevent overcounting if intervals are non-inclusive.

Sweep and Track Max: Iterate through the sorted events while maintaining a running total of active sessions. Keep track of the maximum value this running total reaches.


Time Complexity: $\mathcal{O}(S \log S)$ where $S$ is the number of sessions, dominated by the sorting of the $2S$ events.Space Complexity: $\mathcal{O}(S)$ to store the events list.
'''

sessions = [[1, 5], [10, 15], [5, 12], [2, 8], [4, 7]]

def get_max_overlapping_sessions(sessions):
    events = []
    
    # Deconstruct into start and end events
    for start, end in sessions:
        events.append((start, 1))   # 1 represents a session starting
        events.append((end, -1))   # -1 represents a session ending
        
    print("events", events)
    # Sort events. If times are equal, ending events (-1) come first
    events.sort(key=lambda x: (x[0], x[1]))
    print("events", events)
    
    curr_active = 0
    max_active = 0
    
    # Sweep across the timeline
    for time, event_type in events:
        curr_active += event_type
        if curr_active > max_active:
            max_active = curr_active
            
    return max_active

get_max_overlapping_sessions(sessions)