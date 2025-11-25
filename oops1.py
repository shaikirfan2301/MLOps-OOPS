#initiate class
class employee:
    #constructor
    def __init__(self):
        self.id =123
        self.salary = 10000
        self.designation = "developer"
    #method to display employee details

    def travel(self, destination):
        print("this travel method is called manually")
        print("travelling to", destination)


sam = employee()

print(sam.id)
print(sam.salary)
print(sam.designation)

sam.travel("bangalore") 

print(type(sam))
