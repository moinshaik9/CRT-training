'''
Iterators:
gives one element at a time based on demand

iterable : is an objectt can be looped
1.list
2.tuple
3.set
4.dict
5.string


examples:
nums = [10,20,30,40]
for  x in nums:
    print(x)
    
iterable_object = [1,2,3,4]
it= iter(iterable_object)
print(it)

'''

# iterable_object = "Python"
# #it= iter(iterable_object)
# print(it)
# print(next(it))
# # print(it)
# # print(next(it))
# # print(next(it))
# # print(next(it)) #iteration stopped

# nums = [1,2,3,4]
# it = iter(nums)
# while True:
#     try:
#         x= (next(it))
#         print(x)
#     except StopIteration:
#         break

# t =(1,2,3)
# it = iter(t)
# print(it)
# d = {'a':10,'b':20}
# it =iter(d)
# print(next(it))
# print(next(it))

# #no iterator
# nums = [i for i in range(100000)]
 
#iterator approach
#nums = iter(range(100000))

#creating a custom iterator
# count

# class Count:
#     #constructor
#     def __init__(self,limit):
#         self.num =1
#         self.limit = limit
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.num >self.limit:
#          raise StopIteration
#         x = self.num
#         self.num+=1
#         return x
# #object creation
# c = Count(5)
# for i in c :
#     print(i)

#create a custom iterator for even numbers

class Evennumbers:
    #constructor method
    def __init__(self,limit):
        self.num = 2
        #max limit
        self.limit=limit
    #this method makes the object iterable
    # it returns the iterator object itself    
    def __iter__(self):
        return self
    #next value during iteration 
    def __next__(self):
        if self.num>self.limit:
            raise StopIteration
        x = self.num
        self.num +=2
        return x
e  = Evennumbers(100)
for i in e:
    print(i)