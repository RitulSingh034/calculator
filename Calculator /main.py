from calculator import add,subtract ,multiply,divide


num1 = float(input("ENTER THE FIRST NUMBER :"))
num2 = float(input("ENTER THE SECOND NUMBER:"))

operation =input("CHOOSE AN OPERATION(+,-,*,/):")

if operation =="+":
  result = num1 +num2
  print("ANSWER",result)

elif   operation == "-":
  result =num1-num2
  print("ANSWER",result)


elif operation == "*":
  result = num1*num2
  print("ANSWER",result)


elif operation == "/":
  if num2 == 0:
    print("CANNOT DIVIDE BY ZERO")
  else:
  
   result=num1/num2
   print("ANSWER",result)

else :
  print("INVALID OPERATION")