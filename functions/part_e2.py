x = 10 
def show(): 
    x = 5 
    print("inside:", x)

show()
# The output will be x = 10 outside and x = 5 inside show(), because show() looks for a local variable before a global variable, following the LEGB rule.