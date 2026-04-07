#create class
class Upper():
    #create a constructor
    def __init__(self):
        self.str1=""
    #method used to get input from user
    def getinput(self):
        self.str1=input("Enter a string: ")
    #method to convert onput inti caps
    def uppercase(self):
        print("in uppercase: ",self.str1.upper())
#create an object to run class methods
obj=Upper()
obj.getinput()
obj.uppercase()