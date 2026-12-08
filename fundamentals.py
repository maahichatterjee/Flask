#muliply two numbers 

def multiply(a,b):
  result=a*b
  return result
print (multiply(1,2))
print("------------")

#factorial of 5 using while loop
# def factorial(a):
#   n=a
#   result=1
#   while(n!=0):
#     result=result*n  # = 1*5 = 5 =result
#     n=n-1            # =  5-1 =4 =n
#   return result
# print(factorial(5))   
# print("------------")

#for loop to print from 1 to 5
for i in range(5, 0, -1):
  print(i)
print("------------")

# factorial for 5 using for loop 
def factorial(a):
  result =1
  for i in range (a,0, -1):
    result = result *i
  return result
print (factorial(5))  
print("------------")    
 
  




