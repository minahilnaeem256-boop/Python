#WRITING TO A FILE
shoppingfile = open("newfile.txt", "w")
shoppingfile.write("Shopping List\n")
shoppingfile.write("1. Milk\n")
shoppingfile.write("2. Bread\n")
shoppingfile.write("3. Eggs\n")
shoppingfile.write("4. Apples\n")
shoppingfile.close()
print("Shopping list created successfully!")

#OPENING AND READING A FILE
shoppingfile = open("newfile.txt", "r")
print("\nFull Shopping List")
content = shoppingfile.read()
print(content)
shoppingfile.close()

#APPENDING TO A FILE
shoppingfile = open("newfile.txt", "a")
shoppingfile.write("5. Rice\n")
shoppingfile.write("6. Butter\n")
shoppingfile.write("7. Juice\n")
shoppingfile.close()

print("New items added to the shopping list!")


#READING THE UPDATED FILE
shoppingfile = open("newfile.txt", "r")

print("\nUpdated Shopping List")
updatedcontent = shoppingfile.read()
print(updatedcontent)
shoppingfile.close()


#READING LINE BY LINE
shoppingfile = open("newfile.txt", "r")

print("\nReading Shopping List Line by Line")

line_number = 1

for line in shoppingfile:
    print("Line", line_number, ":", line.strip())
    line_number = line_number + 1

shoppingfile.close()


