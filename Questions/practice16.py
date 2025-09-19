def is_pallindrome(s):
    return s == s[::-1]

word = "racecar"
print(is_pallindrome(word))