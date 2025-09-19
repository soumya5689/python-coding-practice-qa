class Solution:
    def romanToInt(self, s):
        roman_values = {
            'I': 1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        result = 0

        for i in range(len(s) - 1, -1, -1):
            curr_value = roman_values[s[i]]

            if i < len(s) -1 and curr_value < roman_values[s[i] + 1]:
                result -= curr_value
            else:
                result += curr_value
                
        return result