
card = ("Maya", 9, "B")

print("Student:", card[0])
print("Grade and section:", card[1:3])

monday_list = ["Maths", "Science", "English", "Maths", "Art"]
tuesday_list = ["Maths", "History", "English", "Music", "History"]

monday = set(monday_list)
tuesday = set(tuesday_list)

print("Monday:", len(monday), sorted(monday))

monday.discard("Art")
tuesday.add("Computing")
monday.discard("Dance")

print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))


print("Both days:", sorted(monday & tuesday))

print("Either day:", sorted(monday | tuesday))

print("Only Monday:", sorted(monday - tuesday))

print("Exactly one day:", sorted(monday ^ tuesday))
