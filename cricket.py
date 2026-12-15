print (" learning lists b managing score card data of cricket  ")
n = int (input ("enter no of over : "))

runs = []

for i in range (n) :
    score = int (input (f" enter runs scored in {i + 1} over "))
    runs.append (score)
    total_run = sum (runs)
    print ("runs scored in '{i + 1}' overs ",total_run )
print(" over innings score is :",total_run)
 


    