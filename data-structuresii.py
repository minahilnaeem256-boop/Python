pasta = ("Pasta Arrabiata", "Italian", 20, "Medium")
burrito= ("Veg burrito", "Mexican", 45, "hard")
recipes = (pasta,burrito)

print(recipes)
print("Recipe 1:", pasta)
print("Name:", pasta[0])
print("Level:", pasta[-1])
print("Cuisine and minutes", pasta[1:3])
print("Pasta card:")
for item in pasta:
    print(item)

pasta_list= ["tomato","cheese","olive oil", "garlic", "chilli"]
burrito_set={"rice","oregano","garlic","chilli","onion"}
pasta_set = set(pasta_list)
print("pasta items:", len(pasta_set), sorted(pasta_set))

extra= input("add an ingredient:")
pasta_set.add(extra)
pasta_set.discard("garlic")

print("Updated pasta:", sorted(pasta_set))
print("Every item:", sorted(pasta_set | burrito_set))
print("Shared items", sorted(pasta_set & burrito_set))
print("Only pasta", sorted(pasta_set-burrito_set))
print("Not shared:", sorted(pasta_set^burrito_set))

print("Is garlic in pasta", "garlic" in pasta_set)
print("Empty braces:", type({}).__name__)
print("Empty set:", type(set()).__name__)
print("shared with empty set:", pasta_set & set())
