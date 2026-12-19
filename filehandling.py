#writing to a file
newfile= open("myfile.txt", "w")
newfile.write("\ntask1: Wake up at 5:00")
newfile.write("\ntask2: Pray fajar")
newfile.write("\ntask3: Complete homework")
newfile.write("\ntask 4: Get ready for college")
newfile.close()
#reading a file
file= open("myfile.txt","r")
content= file.read()
print("My todo list:")
print(content)
file.close()
#appending data to a file
file= open("myfile.txt","a")
file.write("\ntask5: Take classes")
file.write("\ntask6: Have lunch")
file.close()
#reading after appending data
file=open("myfile.txt", "r")
mycontent= file.read()
print(mycontent)
file.close()
