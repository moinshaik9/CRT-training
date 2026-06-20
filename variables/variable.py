
#inner explanation of the code
# The outer loop runs from 1 to 5 (inclusive), which means it will execute 5 times.
# The inner loop runs from 1 to the current value of 'i' (inclusive).
# In the first iteration of the outer loop (i=1), the inner loop will run once, printing one asterisk.
# In the second iteration of the outer loop (i=2), the inner loop will run
# twice, printing two asterisks.
# This pattern continues until the outer loop reaches 5, at which point the inner loop will run five times, printing five asterisks.
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end="")
    print()
    
    '''
    print the number  right angle triangle '''