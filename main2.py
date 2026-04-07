class Employee():
    #constuctor
    def __init__(self):
        print("Employee created")
    #destuctor
    def __del__(self):
        print("Created a destructor")
#method-create an object
def create_obj():
    print("Object creation")
    obj=Employee()
    return obj
print("Making a function call")
object=create_obj()