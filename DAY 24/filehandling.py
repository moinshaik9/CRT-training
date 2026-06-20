'''
files helps store data permanently
file handling:
is a process of
1.creating files
2.reading the files
3.writing files
4.updating files
using python
why file handling?
data disappers after the program ends


with files:
1.store data perm
2.data sharing possible
3.reports/logs can be generate

types of files ???
text files:
1.  .txt
2.  .csv
3.  .py
4.  .json
2.binary files:
1.images
2.videos
3.pdf's

#opening the files:
syntax:
file = open("filename","mode")
'''
# #r will tell to python that
# #line doesnt have any escaping 
# file = open(r"C:\Users\vissa\Desktop\python class\day24  16\data.txt","r")
# print(file)

'''
file modes
mode            meaning
r              reading the file
w              writing
a              append
x              create
r+             read+write
w+             write+read
a+             append+read
rb             read binary
wb             write binary
'''
# try:
#     file = open(r"C:\Users\vissa\Desktop\python class\day24  16\data1.txt","r")
#     data = file.read()
#     print(data)
#     file.close()
#     file.close()
# except FileNotFoundError as e:
#     print("no file found",e)    

#write mode: w
# file = open(r"C:\Users\vissa\Desktop\python class\day24  16\data.txt","w")
# file.write("hello students")
# file.close()


#creates file if not exists
#deletes the old and add new content


#append - mode: adds the data at end
# file = open(r"C:\Users\vissa\Desktop\python class\day24  16\data.txt","a")
# file.write("\nhow are you")
# file.close()


# #create mode - x
# file = open("newfile.txt","x")
# #gives fileexistserror if already available


# #read ()
# file = open("newfile.txt","r")
# print(file.read())
# file.close()

# #read line()
# file = open("newfile.txt","r")
# print(file.readline())
# file.close()

# #3.readlines()-reads multiple lines
# file = open("newfile.txt","r")
# lines = file.readlines()
# print(lines)
# #readlines converts into list


# #write()-->write the data to file
# file = open("newfile.txt","w")
# file.write("manish\n")
# file.write("rahu\n")
# file.close()


# #writelines():write list data
# names = ["rahul\n","anjali\n","rajesh"]
# file = open("newfiles.txt","w")
# file.writelines(names)
# file.close()

# #pointer methods:
# #returns the current cursor position
# #tell()
# file = open("newfiles.txt",'r')
# print(file.tell())
# file.read(5)
# print(file.tell())
# file.close()


# #seek():moves the cursor position
# file = open("newfiles.txt","r")
# file.seek(3)
# print(file.read())
# file.close()




class EmptyFileError(Exception):
    pass
class FileAnalyzer:
    def analyzer(self,filename):
        try:
            file = open(filename)
            content = file.read()

            if content.strip() == "":
                raise EmptyFileError("File is empty")
            lines = len(content.splitlines())
            words = len(content.split())
            characters = len(content)
            file.close()
            # Disply the outputs
            print("Lines : ",lines)
            print("Words : ",words)
            print("characters : ",characters)

        except (FileNotFoundError, EmptyFileError, PermissionError) as e:
            print(e)

filename = input("Enter the fileName : ")
f = FileAnalyzer()
f.analyzer(filename)                            



#binary file handling
file = open("image.jpeg","rb")
data = file.read()
print(data)
file.close()
