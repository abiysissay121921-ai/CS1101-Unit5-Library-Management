# Question 4: List Indexing and Slicing

borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# Get records from week 2 to week 5
week_records = borrowed_books[1:5]

# Update the borrowing record for week 1
borrowed_books[0] = 20

# Display the results
print("Records from week 2 to week 5:", week_records)
print("Updated weekly borrowing statistics:", borrowed_books)
