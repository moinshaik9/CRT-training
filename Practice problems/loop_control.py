
i = 100
while i <50:
     if i ==5:
         break
     print
     i+=12
    
# #example continue
for i in range(1,11):
     if i ==52:
         continue
     print(i)
    
     #pass 
     for i in range (1,111):
         pass
    
#     example = include break,continue,pass in program



      #summary:
'''
diff btw for and while
for: used when num of iterations are known
Best for iterating over the sequences

while:unkown num of iterations
best for conditions controlled loops
best  for conditions based repetition
it executes until the condition is true

Q2:what makes the loop infinite?
when  condition never mets false becomes an infinite loop

Q3:can we use else withh while?
i=1
while i<=3:
print(i)
i+=1
else:
print("loop is finished")
Note: Else wont work if there is a break statement        
'''

