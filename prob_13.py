class Solution:
    def romanToInt(self, s: str) -> int:
        ROMAN_VALUES = {
            "M": 1000,
            "D": 500,
            "C": 100,
            "L": 50,
            "X": 10,
            "V": 5,
            "I": 1
        }

        total = 0

        while len(s) > 0:
            
            # sets left and right values
            left_value = ROMAN_VALUES[s[0]]
            right_value = 0
            if len(s) > 1:
                right_value = ROMAN_VALUES[s[1]]

            # compares left and right values to determine what the int value is
            
            # checking to see if its just the value
            if(left_value > right_value):
                total += left_value
                s = s[1:]
            # checking to see if the left value than right is less indicating value needs to be reduced
            elif(left_value < right_value):
                total += right_value - left_value
                s = s[2:]
            # if left and right are same value, just adds left
            else:
                total += left_value
                s = s[1:]
           
        return total
