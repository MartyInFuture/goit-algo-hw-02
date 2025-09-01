from collections import deque

def is_palindrome(word):
    dq = deque()
    normalized_word = ''.join(ch for ch in word.casefold() if not ch.isspace())

    for i in normalized_word:
        dq.append(i)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True
    

test_cases = [
    'asdfjkl', #False
    'aSdffdsa', #True
    'asdfdsA', # True
    'asdf dsA', #True
]

if __name__ == '__main__':
    for i in test_cases:
        print(f"is {i} a palindrome: ", is_palindrome(i))

