quick-reference checklist for Interval Manipulation based on the three distinct problems we discussed.

Karat uses these exact formats. The secret here is knowing whether to keep the intervals as [start, end] pairs, or break them apart into individual events.

📅 The Interval Manipulation Master Checklist
1. Merge Overlapping Intervals
The Goal: Combine all overlapping time windows into a single, continuous interval (e.g., combining overlapping meeting schedules).

The Strategy:

Sort the intervals explicitly by their start times: intervals.sort(key=lambda x: x[0]).

Create a merged = [] list and append the first interval to it.

Loop through the remaining intervals. Compare the current interval's start time with the end time of the last interval in your merged list:

If they overlap (current_start <= last_end), update the end time of the last interval to be the maximum of both: merged[-1][1] = max(merged[-1][1], current_end).

If they don't overlap, simply append the current interval to your merged list.

2. Find Free Time / Gaps
The Goal: Find the open, unbooked time slots during a workday across one or multiple schedules.

The Strategy:

First, Merge all intervals using the exact strategy above. This gives you a clean, non-overlapping timeline of "busy times."

Loop through your clean merged list from index 0 to len(merged) - 1.

The free time gap is simply the space between where one busy slot ends and the next one begins: gap = [merged[i][1], merged[i+1][0]].

Edge Case Reminder: Don't forget to check if there is free time between the start of the workday (e.g., 0) and your first busy slot, or between your last busy slot and the end of the workday!

3. Find the Most Busy Room (Overlapping Count)
The Goal: Find out how many rooms are needed at peak times, or find the most crowded time window.

The Strategy (The Chronological Sweep-Line):

Do not try to merge or compare intervals side-by-side. Instead, break each interval [start, end] apart into two independent events: (start, +1) and (end, -1).

Collect all events into a single list and sort them chronologicaly by time.

The Critical Sorting Rule: If a start and an end happen at the exact same time, sort the end event (-1) before the start event (1) if rooms can be instantly shared: events.sort(key=lambda x: (x[0], x[1])).

Iterate through the timeline, keeping a running total: current_rooms += change. Track the max_rooms encountered during the sweep.

This complete checklist covers the entire spectrum of interval questions they can ask.