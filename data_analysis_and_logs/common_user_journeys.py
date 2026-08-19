'''
we now want to find common user journeys.

We want to find any two users who have visited the exact same domain at some point in their logs. 

Write a function that takes the log data as input and returns a data structure containing all pairs of users
and the list of domains they both visited.

Requirements
Each pair should only be returned once (e.g., if you return ("user_1", "user_2"), do not also return ("user_2", "user_1")).

The order of domains in the common list does not matter, but there should be no duplicate domains in a pair's list.

If a pair of users has no domains in common, you can either omit them or map them to an empty list (either is fine, but omitting them is cleaner!).

Example
Using the same logs list:

Python
'''

logs = [
    (10, "user_1", "google.com"),
    (15, "user_2", "yahoo.com"),
    (20, "user_1", "wikipedia.org"),
    (5,  "user_1", "google.com"),
    (30, "user_2", "wikipedia.org"),
    (25, "user_3", "reddit.com")
]

# Expected Output:
# {
#     ("user_1", "user_2"): ["wikipedia.org"],
#     ("user_1", "user_3"): [], # or omit
#     ("user_2", "user_3"): []  # or omit
# }
# Note: "user_1" and "user_2" both visited "wikipedia.org". 
# "google.com" was only visited by "user_1".

# Group the domain for each users
'''
Step-by-Step Strategy Refinement
Group Domains by User (Spot on!):

You iterate through the logs and build a dictionary mapping user -> domains.

Pro Tip for Tomorrow: Instead of appending to a list and converting to a set later, initialize your dictionary with sets right from the start! You can use collections.defaultdict(set). This automatically handles duplicates if a user visits the exact same domain multiple times in the logs.

Generate Unique Pairs (Perfect):

You grab user_list = list(user_map.keys()).

You run your nested loop: for i in range(len(user_list)) and for j in range(i + 1, len(user_list)).

This guarantees every pair is completely unique.

Find the Common Journey (Intersection):

Inside that nested loop, you can immediately grab user1 and user2.

Since their domains are already sets, you can find the common ones instantly using the intersection operator (&).

Add the result directly to your final output dictionary.
'''
from collections import defaultdict

def find_common_user_journeys(logs):
    # Step 1: Group unique domains by user right away using a set
    user_domains = defaultdict(set)
    for timestamp, user, domain in logs:
        user_domains[user].add(domain)
        
    user_list = list(user_domains.keys())
    result = {}
    
    # Step 2: Nested loop using your i and i+1 logic for unique pairs
    for i in range(len(user_list)):
        for j in range(i + 1, len(user_list)):
            user1 = user_list[i]
            user2 = user_list[j]
            
            # Step 3: Use the intersection operator (&) on the sets
            common_domains = user_domains[user1] & user_domains[user2]
            
            # Convert back to a list for the final required output format
            result[(user1, user2)] = list(common_domains)
            
    return result
    