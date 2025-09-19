#Zigzag conversion

class Solution:
    def convert(self, s:str, numRows:int) -> str:
        if numRows ==1 or numRows >= len(s):
            return s
        
        rows = [""] * numRows
        row = 0
        down = True

        for char in s:
            rows[row] += char
            if row == 0:
                down = True
            elif row == numRows -1:
                down = False
            
            if down:
                row += 1
            else:
                row -= 1
        return "".join(rows)