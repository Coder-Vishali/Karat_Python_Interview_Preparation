'''
 Question 5: Dynamic Programming / String Matching
 As an AI engineer working with NLP and document parsing, you might get a text-matching or backtracking question. Karat frequently uses a simplified word-wrapping or keyboard-distance problem.  The Problem: Word Wrap / String FittingPrompt: You are given an array of words and a maximum line length. You want to group these words into lines such that the length of the words in each line does not exceed the maximum limit (accounting for spaces between words). Return the list of formatted lines.
 
 Why Karat loves this: It tests greedy algorithm logic, array manipulation, and edge-case handling (like when a single word is exactly the maximum length).
 '''
 
words = ["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog"]
max_length = 15

# Expected Output:
# [
#   "The quick brown",  # Length 15
#   "fox jumps over",   # Length 14
#   "the lazy dog"      # Length 12
# ]

def limit_words_per_line(words, max_len):
    lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        # Check if adding this word + a space exceeds the limit
        # (current_length + len(word) + 1 space if there is already a word)
        space_needed = 1 if current_line else 0
        if current_length + len(word) + space_needed <= max_len:
            current_line.append(word)
            current_length += len(word) + space_needed
        else:
            # commit the current line
            lines.append(" ".join(current_line))
            
            # start the new line with the current word
            current_line = [word]
            current_length = len(word)
            
    print(current_line)
         
    if current_line:
        # commit the current line
        lines.append(" ".join(current_line))
           
    return lines

lines = limit_words_per_line(words, max_length)
print(lines)