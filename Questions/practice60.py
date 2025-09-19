class Solution:
    def lengthOfLastWord(self, str):
        str = str.strip()
        if not str:
            return 0
        words = str.split(" ")
        return len(words[-1])
    

def lengthOfLastWord(self, str):
    count = 0
    for i in range(len(str) -1, -1, -1):
        if str[i] != " ":
            count += 1
        elif count > 0:
            return count 
    return count