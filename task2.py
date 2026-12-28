class Book:
    
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    
    def display_info(self):
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"Price  : ₹{self.price}")
        print("-" * 30)

book1 = Book("Automate the Boring Stuff", "Al Sweigart", 1200.00)
book2 = Book("The Pragmatic Programmer", "Andrew Hunt", 1650.00)
print(f"Directly accessed title of Book 1: {book1.title}\n")
print("--- Book Details ---")
book1.display_info()
book2.display_info()
