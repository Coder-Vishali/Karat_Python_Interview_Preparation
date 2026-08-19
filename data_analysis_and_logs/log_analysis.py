'''
This problem revolves around domain histories and clickstream log data—a classic Karat theme that tests string parsing,
hash maps, and data tracking.  
The Scenario: Log Analysis
Imagine we have a collection of log entries where each entry contains a 
timestamp (as an integer), a user ID, and a domain they visited.

For Part 1, we want to analyze this log to identify user browsing sessions.Part 1 

Prompt
Write a function that takes this log data as input and
returns a data structure showing the earliest and latest timestamp recorded for each user.Input Format
The input is a list of tuples (or lists), where each tuple represents a single log entry:
[(timestamp, user_id, domain), ...]

Expected Output
Your function should return a dictionary (or hash map) 
where:The keys are the user IDs.The values are a list or tuple containing [earliest_timestamp, latest_timestamp].
'''

logs = [
    (10, "user_1", "google.com"),
    (15, "user_2", "yahoo.com"),
    (20, "user_1", "wikipedia.org"),
    (5,  "user_1", "google.com"),
    (30, "user_2", "wikipedia.org"),
    (25, "user_3", "reddit.com")
]

# Expected Output (order of keys does not matter):
# {
#     "user_1": [5, 20],
#     "user_2": [15, 30],
#     "user_3": [25, 25]
# }

# Group the user by timestamps

from collections import defaultdict

user_map_to_timestamps = defaultdict(list)
for timestamps, users, domain in logs:
    user_map_to_timestamps[users].append(timestamps)
    
print("user_map_to_timestamps", user_map_to_timestamps)

# Output variable
out = {}

# Sort the timestamps for each user
for user, timestamps in user_map_to_timestamps.items():
    print("user", user)
    print("timestamps", timestamps)
    timestamps.sort()
    print("timestamps", timestamps)
    out[user] = [min(timestamps), max(timestamps)]
    # Alternative
    # out[user] = [timestamps[0], timestamps[-1]]
    
print("out", out)