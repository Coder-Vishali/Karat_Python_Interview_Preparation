'''
he Problem:
Given a string expression containing only positive integers, +, -, and spaces, evaluate it and return the result.
'''

def calculate(s: str) -> int:
    total = 0
    current_num = 0
    sign = 1  # 1 means positive, -1 means negative
    
    for char in s:
        if char.isdigit():
            current_num = (current_num * 10) + int(char)
            
        elif char in ('+', '-'):
            # 1. Commit the previous number to our total
            total += current_num * sign
            # 2. Reset current number for the next digit group
            current_num = 0
            # 3. Update the sign flag
            sign = 1 if char == '+' else -1
            
    # Don't forget to add the very last number after the loop ends!
    total += current_num * sign
    return total

# Test
print(calculate("1 + 12 -  3")) # Output: 10