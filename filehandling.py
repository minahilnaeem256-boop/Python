#writing to a file
newfile= open("myfile.txt","w")
newfile.write("\nTask1: Wake up at 5:00")
newfile.write("\nTask2: Pray namaz")
newfile.write("\nTask3: Complete homework")
newfile.write("\nTask4: Get ready for college")
newfile.close()
#opening a file in read mode
File=open("myfile.txt","r")
contents= File.read()
print("my to-do list")
print(contents)
File.close()
#appending data in a file
file=open("myfile.txt","a")
file.write("\nTask5: Attend classes")
file.write("\nTask6: Have lunch")
file.close()
#opening the updated file
file=open("myfile.txt","r")
content= file.read()
print(content)