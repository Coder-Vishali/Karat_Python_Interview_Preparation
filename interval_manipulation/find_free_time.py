'''
Part 2: "Find Free Time"
Recall the setup:

Workday: [0, 20]

Merged Busy Intervals: [[1, 6], [8, 10], [15, 18]]

Expected Output: [[0, 1], [6, 8], [10, 15], [18, 20]]

How would you use your merged busy list and the workday limits (0 and 20) to find these free gaps? Walk me through your strategy!

'''
'''
, we can use a timeline tracking pointer (let's call it current_time).

Start current_time at the beginning of the workday: current_time = workday[0] (which is 0).

Loop through each busy interval:

If the busy interval's start time is greater than our current_time, we found a gap! 
The gap is [current_time, busy_start]. We add it to our list.

Then, we "jump" our pointer to the end of this busy meeting: current_time = busy_end.

After the loop, if current_time is still less than the end of the workday, we add one last gap: [current_time, workday[1]].
'''

workday = [0, 20]
busy_intervals = [[1, 6], [8, 10], [15, 18]]

def find_free_time_clean(workday, busy_intervals):
    busy_intervals.sort()
    free_intervals = []
    
    # Start tracking time from the beginning of the workday
    current_time = workday[0]
    
    for start, end in busy_intervals:
        # If there's a gap between our current time and the meeting start
        if start > current_time:
            free_intervals.append([current_time, start])
        
        # Advance our current time pointer to the end of this meeting
        # Use max to handle potential overlapping/nested meetings safely
        current_time = max(current_time, end)
        
    # Check if there is remaining time left at the end of the day
    if current_time < workday[1]:
        free_intervals.append([current_time, workday[1]])
        
    print(free_intervals)

find_free_time_clean(workday, busy_intervals)
# Output: [[0, 1], [6, 8], [10, 15], [18, 20]]