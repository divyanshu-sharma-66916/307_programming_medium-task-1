# library book managementr
books = []   # list to store books

def add_book(): #funtion to add books
    book_name = input("Enter book name: ")
    author = input("Enter author name: ")
    books.append([book_name, author])
    print("Book added!\n")

def search_book(): #function to search books
    search = input("Enter book name to search: ")
    for i in books:
        if i[0].lower() == search.lower():
            print("Found:", i[0], "by", i[1])
            return
    print("Book not found\n")

def show_books(): #function to show all books
    if len(books) == 0:
        print("No books in library\n")
    else:
        print("All Books:")
        for i in books:
            print(i[0], "by", i[1])
        print()

while True: #shows options to user
    print("1. Add Book")
    print("2. Search Book")
    print("3. Show All Books")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        search_book()
    elif choice == "3":
        show_books()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Wrong choice, try again\n")
