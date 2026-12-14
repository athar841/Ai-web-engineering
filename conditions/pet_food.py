# Pet Food Recommendation
# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).

pet_species = input("Enter a Pet species: ").strip().lower()
pet_age = int(input("Enter Pet age in year: "))

if pet_species == "dog":
    if pet_age < 2:
        print("Puppy food")
    else:
        print("senior dog food")
elif pet_species == "cat":
    if pet_age > 5:
        print("senior cat food")
    else:
        print("Kitten food")
else:
    print("invalid pet species")
