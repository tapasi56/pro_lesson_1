class Student():
   name = ""
   age = 12
   schoolclass = "6th A"
   house = "Sapphire"
   classteacher = "Poonam Ma'am"

   def _init_(self):
        print("Making a new student")
    
   def change_details(self):  
        print("Enter your age: ")
        self.age = int(input())
        print("Enter the name of the student: ")
        self.name = input()

   def show_details(self):
        print("The details of the student are :")
        print(self.name)
        print(self.age)

Aabha = Student()
Aabha.change_details()
Aabha.show_details()
Shivani = Student()



      