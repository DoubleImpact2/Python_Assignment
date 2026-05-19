# guru_fellows = ("apple", "banana", "cherry")
# print(guru_fellows)

# guru_fellows = {"apple", "banana", "cherry"}
# print(guru_fellows)


# Doom = {
#     "Name": "Dave",
#     "Age": 10000,
#     "Occupation": "Doom Slayer",
#     "car": "Prawler",
# }
# print(Doom)

# Age = 23
# if Age > 18:
#     print("you are an adult")
#     print("keep playing with your life")
#     print("no go find work")
# else:
#     print("you be small boy")

# A = 23
# B = 42
# if A > B:
#     print("A is bigger")
# elif A < B:
#     print("B is bigger")


# users = ["admin", "editor", "guest", "unknown"]

# for user in users:
#     if user == "admin":
#         print("Full access granted")
#     elif user == "editor":
#         print("Edit access granted")
#     elif user == "guest":   
#         print("Limited access granted")           
#     else:
#          print("No access")  

# def welcome_name():
#     print("Welcome to my home")
# welcome_name()

# #A fuction is a block of code that performs a specific task , it is only run when it is called.
# #A paremeter is a placeholder inside the function definition, it's like an empty box waiting to be filled by values when a function is called 
# #while
# #An argument is a value that's being passed to the function when it's called.


# def notify_user(name,status):
#     if status == "paid":
#         print(f"Hello {name}, your order is being processed.")


#     elif status == "pending":
#         print(f"Hello {name}, your payment is pending.")


#     elif status == "cancelled":
#         print(f"Hello {name}, your order has been cancelled.")


#     else:
#         print(f"Hello {name}, invalid order status.") 



# notify_user("Alice", "paid")
# notify_user("Bob", "pending")
# notify_user("Charlie", "cancelled")


#create a class Book
# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages

#     def __str__(self):
#         return f"{self.title} by {self.author} with just {self.pages} pages only"

# book1 = Book("The lone wolf", "Blessed Mbang", 20)
# book2 = Book("Expensive Water", "David Oshodi", 30)
# book3 = Book("VicTHOR", "Victor Esin", 15)

# print(book1)
# print(book2)
# print(book3)