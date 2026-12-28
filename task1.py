class Book:
    
    title = ""
    author = ""
    price = 0.0

    # Method to display book details
    def display_info(self):
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"Price  : ₹{self.price}")
        print("-" * 30)

book1 = Book()
book1.title = "Python Crash Course"
book1.author = "Eric Matthes"
book1.price = 1450.00
book2 = Book()
book2.title = "Clean Code"
book2.author = "Robert C. Martin"
book2.price = 1800.00
print("--- Book Inventory ---")
book1.display_info()
book2.display_info()
