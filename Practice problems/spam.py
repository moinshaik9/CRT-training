
#sms ---> click on this link to claim your money
#email ---> click on this link to claim your money

#if "sms" has  click on link to claim your money then print "This is a spam"
 #use nested if or elif ladder to solve this problem
#message = input() 
#if "win money" in message:
   # if "click on this link" in message:
  #      print("This is a spam")
 
  #taking message from user
  
#message = input("enter the message: ")

#conversion of message to lower
#message =message.lower()

#spam detection 
from email import message

message = input("enter the message: ")
message = message.lower()
if "win money" in message:
    print("Spam message detected")
elif "free offer" in message:
    print("Spam message detected")
elif "click  this link" in message:
    print("Spam message detected")
else:
    print("This is not a spam message")
    

#execution flow
#                    condition1
#                    true?   false?
#                    spam     condition2
#                            true?   false?
#                            spam     condition3
#                                    true?   false?
#                                    spam     not a spam


'''
    a = 10
    b = 10
    a is b ----?true/false
    
    
    is --->

    a in b ? ---? false

     
    
    in ---> checks for the value

    a[1,2,3]
    b[1,2,3]
    c = a

    a  is b ? --false
    a in b ? ---?false
    a is c? --->true
    a in c? --->true
       '''
