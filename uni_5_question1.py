# Question 1: Managing a Book List

books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]

# Add two new books
books.append("The Hobbit")
books.append("To Kill a Mockingbird")

# Remove the damaged book
books.remove("Moby Dick")

# Sort the books alphabetically
books.sort()

# Display the updated book list
print("Available Books:")
for book in books:
    print(book)
