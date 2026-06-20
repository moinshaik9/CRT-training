'''
strings: one of the most important topic 
strings are the sequence of characters:
enclosed --->'',"",''''''''

                        mutability
                         /        \
                     mutable     immutable
                        |            |
                       change      cant change                    
example:
name = "inand kishore"       
name[0] = "a"     ---> error    

# memory space
  Str = "S T R I N G"
 0 1 2 3 4 5 
 #accessing the element
'''


#simple example
'''

name = "A N A N D"
print(name)
print(name[0:2])
print(len(name))
str = "college"
print(len(str))
'''

'''
#slicing:
# str=[start,end,step]
print(str[0:3])

str = "C O L L E G E"
    #   -7-6-5-4-3-2-1
str [-1:-4]
str[6:3]


# str[-1] --->last character
# str[-2]--->second last charater

# str[10] --->index error
# #ommiting start
#str[:3]  ---> col
#str[3:]  -->lege

# C O L L E G E
#   0 1 2 3 4 5 6
#   C     L     E
#   c   L   E   E
# #step slicing:
#str[0:6:2] -->CLE
str[0:6:1] ---> colleg
'''

# reverse your name 
'''
str = "A N A N D"
#[::-1] --> starts from -1 and goes upto and
print(str[::-1])
'''
#string traversal:
'''
name = "c h a l a  p a t h i"
for i in name:
    for i in range(len(name)):
        print(name[i])

'''
'''
name = "chalapathi"
for ch in range(len(name)):
    print(ch,name[ch])
    name.upper()
print(name.upper())    
print(name.lower())

#Title()-->first letters capital
#Str = "python programming"
print(name.title())
#capicalize()
#only first letter will get capital
print(name.capitalize())

college_name = " chalapathi "
#strip -- removes the extra spaces
print(college_name.strip())
'''
'''
#replace:
text = "i love programming"
print(text)

print(text.replace("love","hate"))
print(replace_text)

fruit = "banana"
#find the frequence of "a"
print(fruit.count("a"))
#startswith -->
print(name.startswith("m"))
'''
#endswith
'''
text = "python"
print(text.endswith("on"))
#split()
text = "python c java"
separated = text.split()
print(type(separated))
# use join -->list -->hstring
#pythin-c-java
print("-".join(separated))
new = "-".join(separated)
print(new)
#searching inside the strings
#find() -->
print(new.find("python"))

#using membership operator
print("python" in new)
#index
text = "python"
print(text.index("z"))
'''
#which is safe find() or index?
#find() is safe used
#string formatting
'''name = "anand"
age = 20
print(f"my is {name} and age is {age}")
print("name:",name, "and age is:",age)
#format()
print("welcome {}".format(name))

#escaping characters or sequence
print("hello \n world")
print("Hello \t world")
#R- strings (Regex-regular expressions)
path = "c://downloads/photos/pic.jpeg"
'''
#r --> tells to your interpreter that there are no escaping
#characters in path



'''
#swapcase()  --?
'''
#text = "pyThon"
#print(text.swapcase())

#casefold()  --> stronger lower convers
#print(text.casefold())           

#center ---?
#print(text.center(40))

# task: create a string with your frnds names
#split the names to in a list
# join the string "_"
# traverse over the string and find the index of the person name starting with"A"
#print the person name
#count len of the name & check "a" occurances
#print the frnd name with 30 spaces in center

str = "ananada, narendra, moin, chints" 
names = str.split(",")
print(names)
joined = "_".join(names)
print(joined)
for name in names:
    if name.startswith("a"):
        print(name)
        print(len(name))
        print(name.count("a"))
        print(name.center(30))

