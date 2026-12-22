# This is to revise the different ways i can input data in a python code
#The first and most common way
name = str(input("Enter the name of the user in question:"))
#The second way is by taking multiple inputs
info = input("Enter the month of birth, year of birth and the region born").split()
#This means it is going to be separated by a space and stored in info list
month =str(info[0])
year = int(info[1])
region = str(info[2])
#Now the next one is used when taking 
def parse_value(val):
    try:
      return int(val)
    except ValueError:
       try:
          return float(val)
       except ValueError:
          return val

raw_input = input("Enter the values and let them be separated by a space:").split()
clean_data = [parse_value(val) for val in raw_input]
# • Wrapping int() and float() in try/except ValueError blocks prevents your program from crashing if a user accidentally types letters where a number is expected.

       
