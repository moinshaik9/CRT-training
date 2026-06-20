# source_file = input("Enter source file name: ")
# destination_file = input("Enter destination file name: ")

# try:
#     with open(source_file, "r", encoding="utf-8") as source:
#         content = source.read()

#     with open(destination_file, "w", encoding="utf-8") as destination:
#         destination.write(content)

#     print("File copied successfully!")

# except FileNotFoundError:
#     print("Source file not found.")
# except Exception as e:
#     print("Error:", e)



file_1 = input("Enter file :")
file_2 = input("enter dstnton :")
try:
     with open(file_1, "r", encoding="utf-8") as source:
         content = file_1.read()
     with open (file_2,"w",encoding= "utf - 8") as source:
         file_2.write(content)
     print("success")
     
except FileNotFoundError:
     print("Source file not found.")
except Exception as e:
     print("Error:", e)
     
         