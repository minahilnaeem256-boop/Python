with open("myfile.txt","r") as file:
    for line in file:
        content= line
        print(content)

#converting in lists
with open("myfile.txt","r") as file:
    for line in  file:
        words= line.strip().split()
        print(words, len(words))

#merging contents of files
with open("new.txt","r") as file:
    content= content + file.read() + "\nSecond file\n"
with open("myfile.txt","r") as file:
    content= content + file.read() + "\n"
print(content)

import os

#Checkin if a file exists
if os.path.exists("myfile.txt"):
    print("File exists")
else:
    print("Does not exists")

File2=open("file2.txt","w")
File2.close()

#removing a file
import os
if os.path.exists("file2.txt"):
    os.remove("file2.txt")
else:
    print("File does not exist.")
