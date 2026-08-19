'''
Sliding Window / User Sessionization
This is highly relevant to fraud detection pipelines and transactional security logs.

The Problem: User Access Anomalies
Prompt: Given a list of user resource accesses and their timestamps, identify users who have accessed 
any resource 3 or more times within any rolling 5-minute (300 seconds) window.

'''

access_logs = [
    ["user1", "100", "resourceA"],
    ["user1", "250", "resourceB"],
    ["user1", "350", "resourceA"], # user1: 100, 250, 350 (250s window -> Alert!)
    ["user2", "50",  "resourceC"]
]


from collections import defaultdict

def find_flagged_users(logs):
    # Group users by timestamps
    user_timestamps = defaultdict(list)
    for user,timestamp,resource in logs:
        user_timestamps[user].append(int(timestamp))
        
    print("user_timestamps", user_timestamps)
    
    flagged_users = set()
    
    # print("user_timestamps.items()", user_timestamps.items())
    # Sort the timestamps in chronological order
    for user, times in user_timestamps.items():
        times.sort()
        
        # use a sliding window to check for 3 requests in <=300 seconds
        for i in range(len(times)-2):
            if times[i+2]-times[i]<=300:
                flagged_users.add(user)
                break
            
    return list(flagged_users)
    
flagged_users = find_flagged_users(access_logs)

print(flagged_users)

# Approach 2:

logs = [
    ["James", "10", "resource_1"],
    ["James", "20", "resource_2"],
    ["James", "50", "resource_1"],
    ["Revanth", "5", "resource_1"],
    ["James", "80", "resource_3"]
]

def find_flagged_users(logs):
    # Step 1: Group timestamps by user
    user_timestamps = {}
    for user, time_str, _ in logs:
        time = int(time_str)
        if user not in user_timestamps:
            user_timestamps[user] = []
        user_timestamps[user].append(time)
    print("user_timestamps", user_timestamps)
        
    flagged_users = {}
    
    # Step 2: Analyze each user's timeline
    for user, times in user_timestamps.items():
        # Crucial step: timestamps must be sorted!
        times.sort() 
        
        left = 0
        # Sliding window
        for right in range(len(times)):
            # Shrink window from left if it exceeds 60 minutes
            while times[right] - times[left] > 60:
                left += 1
            
            # Check if we have at least 3 accesses in the current window
            if right - left + 1 >= 3:
                # Store the exact timestamps that triggered the flag
                flagged_users[user] = times[left:right+1]
                break # We only need to report the first matching window per user
                
    return flagged_users

find_flagged_users(logs)