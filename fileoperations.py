file=open("myfile.txt","w")
file.write("hello")
file.write("\nmy name is Minahil")
file.write("\nI study in college")
file.close()

#READING THE CONTENT OF THE FILE
file= open("myfile.txt","r")
content= file.read()
print(content)
file.close()

#READING CERTAIN CHARACTERS FROM THE FILE
file=open("myfile.txt","r")
char=int(input("enter the number of characters to read from the file:"))
content= file.read(char)
print(content)
file.close()

#READING LINE BY LINE
file=open("myfile.txt","r")
newcontent= file.readlines()
print(newcontent)
for line in newcontent:
    print("Line:",line)
file.close()

#READING WITH INDEX
file=open("myfile.txt","r")
newcontent= file.readlines()
print(newcontent)
for index in range(0, len(newcontent)):
    print(f"Line{index+1}: {newcontent[index]}")
file.close()

#SKIPPING LINES
file=open("myfile.txt","r")
content= file.readlines()
word=input("enter the word of the line u want to skip:")
for line in content:
    if line.startswith(word):
        print("Skipped:",line)
    else:
        print("kept:",line)
file.close()

#PRINTING ONLY ODD NUMBER OF LINES
file=open("myfile.txt","r")
content= file.readlines()
newfile= open("new.txt","w")
for index in range(0,len(content),2):
    newfile.write(content[index])
file.close()

