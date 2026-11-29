age = 20

# # print("Ayesha is " + age)

# print("Ayesha is " + age)
#           ~~~~~~~~~~~~~^~~~~
# TypeError: can only concatenate str (not "int") to str

# fix
print(f"Ayesha is {age} years old.")  # output:Ayesha is 20 year old.
