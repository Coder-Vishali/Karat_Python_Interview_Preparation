'''
 Parentheses ()If you finish Part 1 quickly, the interviewer will immediately give you Part 2:"Now, your expression can also contain parentheses ( and ). Evaluate the expression respecting the order of operations."Example: "1 + (12 - (3 + 4))" $\rightarrow$ "1 + (12 - 7)" $\rightarrow$ "1 + 5" $\rightarrow$ 6.The Strategy: Using a StackParentheses mean "save what you are currently doing, go solve this sub-problem first, then come back to me." In computer science, whenever you need to "pause and resume" operations, a Stack is the perfect data structure.When you hit an opening parenthesis (, push your current total and your current sign onto a stack, then reset total = 0 and sign = 1 to solve the inside of the parentheses as a fresh problem.When you hit a closing parenthesis ), commit the last number inside the parentheses, and then pop the saved sign and old total from the stack to merge them back together!
 '''

def calculate_with_parentheses(s: str) -> int:
    total = 0
    current_num = 0
    sign = 1  # 1 for '+', -1 for '-'
    stack = []  # Stores (historical_total, historical_sign)
    
    for char in s:
        if char.isdigit():
            current_num = (current_num * 10) + int(char)
            
        elif char in ('+', '-'):
            # Commit the number we just finished reading
            total += current_num * sign
            current_num = 0
            sign = 1 if char == '+' else -1
            
        elif char == '(':
            # We need to pause our current calculation!
            # Save the current running total and the sign *before* this parenthesis
            stack.append((total, sign))
            
            # Reset everything to evaluate the brand-new sub-problem inside ()
            total = 0
            sign = 1
            
        elif char == ')':
            # 1. Commit the final number inside the parenthesis
            total += current_num * sign
            current_num = 0
            
            # 2. Pop the historical context from before this parenthesis began
            prev_total, prev_sign = stack.pop()
            
            # 3. Merge the sub-problem result with the historical result
            total = prev_total + (prev_sign * total)
            
    # Add any final trailing number after the loop terminates
    total += current_num * sign
    return total

# --- Testing Nested Parentheses ---
expr = "1 + (12 - (3 + 4))"
result = calculate_with_parentheses(expr)
print(f"Result of '{expr}': {result}") 
# Expected Output: 6