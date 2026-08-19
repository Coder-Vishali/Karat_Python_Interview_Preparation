'''
tests your ability to handle subsegments, sliding windows, or path-finding.

The Scenario
Now, we want to find the longest common continuous user journey between any two users.

A "journey" is defined as the sequence of domains a user visits, ordered by their timestamps.
We want to find the longest consecutive sequence of domains that appear in the exact same order for both users.

Requirements
You must first sort each user's history by timestamp so their journey is chronological.

Find the longest continuous common subarray of domains between any two users.

If there is a tie for the longest, returning any of the tied sequences is fine.

If there are no common domains, return an empty list.
'''

# User 1 journey (chronological): ["google.com", "google.com", "wikipedia.org"]
# User 2 journey (chronological): ["yahoo.com", "wikipedia.org"]
# Longest common continuous journey: ["wikipedia.org"]

# Another example:
# User A: ["home", "about", "products", "checkout", "receipt"]
# User B: ["about", "products", "checkout", "search", "receipt"]
# Longest common continuous journey: ["about", "products", "checkout"] (length 3)

'''

Pointer/Sliding Window approach for finding the longest common continuous sequence
'''

logs = [
    (10, "user_1", "google.com"),
    (15, "user_2", "yahoo.com"),
    (20, "user_1", "wikipedia.org"),
    (5,  "user_1", "google.com"),
    (30, "user_2", "wikipedia.org"),
    (25, "user_3", "reddit.com")
]

from collections import defaultdict

def longest_continuous_journey(logs, user1, user2):
    # Step 1: Ensure logs are in chronological order
    logs.sort(key=lambda x: int(x[0]))
    
    # Step 2: Build the history lists
    user_history = defaultdict(list)
    for timestamp, user, domain in logs:
        user_history[user].append(domain)
        
    journeyA = user_history[user1]
    journeyB = user_history[user2]
    
    # Track the global maximums
    max_len = 0
    longest_sub = []
    
    # Step 3: Your nested loops to find every pair of starting positions
    for i in range(len(journeyA)):
        for j in range(len(journeyB)):
            
            # Your temporary tracking variables for this specific window
            temp_sequence = []
            k = 0
            
            # Your while loop to walk forward together
            while (i + k) < len(journeyA) and (j + k) < len(journeyB):
                if journeyA[i + k] == journeyB[j + k]:
                    temp_sequence.append(journeyA[i + k])
                    k += 1  # Increment step counter
                else:
                    break   # Mismatch! Stop looking at this window
            
            # Your check to see if this is the longest sequence found so far
            if len(temp_sequence) > max_len:
                max_len = len(temp_sequence)
                longest_sub = temp_sequence
                
    return longest_sub

print("Longest common continuous journey", longest_continuous_journey(logs, "user1", "user2"))