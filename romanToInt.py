roman = str(input('Enter a roman value: ').upper())
romanValues = {
          'I': 1,
          'V': 5,
          'X': 10,
          'L': 50,
          'C': 100,
          'D': 500,
          'M': 1000       
}
def romanToInt(string):
          value = 0
          preNum = 0 
          for j in reversed(string):
                    num = romanValues[j]
                    if num < preNum:
                              value -= num     
                    else:
                              value += num
                              preNum = num
          return value
print(romanToInt(roman))
          