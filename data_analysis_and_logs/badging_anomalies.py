'''
Security Badge Access (State Tracking & String Parsing)

This is one of Karat’s absolute favorite questions. It tests your ability to track the state of 
multiple entities over time and find anomalies.

The Problem: Badging Anomalies
Prompt: We have a security system where employees badge in and out of a room. 
Every log entry is a list of [employee_name, "enter" or "exit"].

Due to system glitches, some exit or enter events are missing. 
Write a function that takes these logs and returns two lists:

Employees who entered but never badged out (missing an exit).

Employees who exited but never badged in (missing an entry).

'''

badge_records = [
    ["Martha",   "enter"],
    ["Paul",     "enter"],
    ["Martha",   "exit"],
    ["Steve",    "enter"],
    ["Paul",     "exit"],
    ["Juliet",   "exit"],   # Juliet exited without entering!
    ["Steve",    "enter"],  # Steve entered twice without exiting!
]

# Expected Output:
# Missing Exits: ["Steve"]
# Missing Entries: ["Juliet"]   

'''
Using sets for $O(1)$ lookups and tracking the "current state" of the room is the perfect approach.Let's walk through your logic step-by-step to make sure it handles every edge case cleanly. There is just one tiny nuance in the enter step that we should look at together.Step-by-Step Strategy CheckInitialization:You create currently_in (a set to track who is in the room).You create missing_exits and missing_entries (sets to store the results).This is perfect because sets automatically prevent duplicate names.The Loop & "Exit" Logic (Spot on!):If the action is exit:If they are in currently_in, you remove them. (Correct: they badged out normally).If they are not in currently_in, you add them to missing_entries. (Correct: they exited without entering).The "Enter" Logic (Let's tweak this tiny detail):You mentioned: If it is enter, check if their name is currently present. If it is not present, mark them as missing exit...The adjustment: If they are not in the room and they badge enter, that's actually the normal, expected behavior! We should just add them to currently_in.The anomaly: They catch a missing exit if they try to enter while they are already in currently_in. If they are already inside and they enter again, it means they must have snuck out without badging last time.So the logic should be:If they are already in currently_in $\rightarrow$ Add to missing_exits.Then, regardless, make sure they are in currently_in now.The Post-Loop Cleanup (Don't miss this!):After the loop finishes, anyone who is still left in the currently_in set walked into the building but never badged out before the logs ended.So, you need to add everyone remaining in currently_in to your missing_exits set.
'''
def analyze_badges(badge_records):
    currently_in = set()
    missing_exits = set()
    missing_entries = set()
    
    for name, action in badge_records:
        if action == "enter":
            if name in currently_in:
                # They entered again without exiting first!
                missing_exits.add(name)
            else:
                currently_in.add(name)
                
        elif action == "exit":
            if name in currently_in:
                currently_in.remove(name)
            else:
                # They exited but were never tracked as inside!
                missing_entries.add(name)
                
    # Post-loop: anyone left inside missed their final exit
    for name in currently_in:
        missing_exits.add(name)
        
    return [list(missing_exits), list(missing_entries)]
    
missing_exits, missing_entries = analyze_badges(badge_records)
print("missing_exits", missing_exits)
print("missing_entries", missing_entries)