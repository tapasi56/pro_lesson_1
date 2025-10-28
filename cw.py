
class Book():
    name = ""
    year =  ""
    author = "Enid Blython"

    def __init__(self):
        print("Making a new book!")
    
    def book_info(self):
        self.name = input("What is the name of the book?")
        self.year = int(input("What year was the book made in?"))
        self.author = input("What is the name of the author?")
    
    def show_info(self):
        print("These are the details of the book: ")
        print(self.name)
        print(self.year)
        print(self.author)

Harry_potter = Book()
Harry_potter.book_info()
Harry_potter.show_info()
Monster_High = Book()

        