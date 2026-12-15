#learning lists in python 
marks =[30, 40.4 ,95.3,56.4,71.6]
print (marks)
print (type(marks))
print (marks[0])
print ("sum of 1st and second students marks :", marks [0]+marks [1])

#indexing starts from 0

print (len(marks) )
#can store elements of different dataa type 
student =[ "karan" , 20, "A",95.4] # ("name", age , section , marks )
print (" name of student:", student [0])
print ("marks obtained by student :", student [3])
print (student)

""" differencee between list and string in python 
strings are immutible in python but list can be changed """

#we can access or change   value in list at perticular index but in strings we can only access 

student [0] = "arjun"
student [1]= 30
print ("name of new student ", student [0])

# python operates line by line 
print (student) # check updated list 

