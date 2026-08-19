'''
Question: Log Parsing & Hash Maps (Data-Rich Pattern)
Because this is a Senior/Data Engineering hybrid loop, parsing structured string logs into metrics is a
baseline expectation.

The Problem: 
Domain Click Counts
Prompt: You are given an array of strings representing user click counts on domains. 
Write a function that returns the total click count for each subdomain.

 It uses string splitting, array slicing, and defaultdict for efficient $O(1) lookups.
'''

counts_array = [
    "900,google.com",
    "60,mail.yahoo.com",
    "10,mobile.sports.yahoo.com",
    "1,wikipedia.org"
]



# Expected Output (in any order):
# {"google.com": 900, "com": 970, "mail.yahoo.com": 60, "yahoo.com": 70, ...}


'''
Step-by-Step Strategy Validation
Initialization (Perfect):Using collections.defaultdict(int) to store your totals
is the ideal choice for automatic counter initialization.

Parsing the Input Line (Spot on!):Splitting by space (or comma, depending on the exact mock formatting they provide) 
to isolate the count string and the domain string.Casting the count to an int(count).

Sub-domain Splitting & Slicing (The Magic Step):Suppose the domain is "discuss.leetcode.com".You split it by . 
to get: parts = ["discuss", "leetcode", "com"].When you run your loop for i in range(len(parts)):
When i = 0: parts[0:] is ["discuss", "leetcode", "com"] $\rightarrow$ joins to "discuss.leetcode.com"
When i = 1: parts[1:] is ["leetcode", "com"] $\rightarrow$ joins to "leetcode.com"When i = 2: parts[2:] is ["com"] 
$\rightarrow$ joins to "com"You increment your dictionary for each variation. This is exactly right!'''


from collections import defaultdict

def calculate_clicks_by_domain(counts_array):
    # Create a defaultdict variable with int to store domain total or count
    domain_totals = defaultdict(int)
    print(domain_totals)
    
    # Iterate through the domain countn array
    for each_entry in counts_array:
        # Step 1: Split count and full domain
        count_str, full_domain = each_entry.split(",")
        # Make the count string into integer
        count = int(count_str)
        print("full_domain: ", full_domain)
        
        # Step 2: Extract the sub domains - split it by '.'
        subdomains = full_domain.split(".")
        print("subdomains: ", subdomains)
        
        # Step 3: Accumulate for all subdomain suffixes
        for i in range(len(subdomains)):
            sub_key = ".".join(subdomains[i:])
            print("sub_key", sub_key)
            domain_totals[sub_key] +=count
            
    print("domain_totals", domain_totals)
    return dict(domain_totals)
            
domain_click_counts = calculate_clicks_by_domain(counts_array)
print("domain_click_counts", domain_click_counts)