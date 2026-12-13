# day two of coading 
print (" just doing this to save streak on git hub ")
# i have exam ahead on'  22 dec to 30 dec ' i need to  study too much 
#code to find age in seconds 
age = [ int (x) for x in input ("enter your age in years months days ").split()]

days = age[0] * 365 + age [1] * 30 + age [2]
hours = 24 * days
minutes = 60 * hours 
sec = 60 * minutes 
print ("your age in seconds is  ", sec )
# ADD NEW FEATURE TO IMPROVE CODE 
from datetime import datetime
# knowing what is time righr now 
now = datetime.now()
print("date and time now is ",now)
