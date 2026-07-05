from librarymanager import LibraryManager

manager = LibraryManager()
manager.load_books()

while True:
    # Print Menu
    print("========== Library ==========")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Show All Books")
    print("8. Statistics")
    print("9. Exit")
    print("=============================")

    choice = input("Choice: ")
    if choice == "1":
        print("========== Add Book ==========")
        manager.get_book_parameters()
    elif choice == "2":
        print("========== Remove Book ==========")
        remove_isbn = input("please enter book isbn you want to remove ")
        book = manager.search_by_isbn(int(remove_isbn))
        if book:
            manager.remove_book(book)
        else:
            print("Book not found.")
    elif choice == "3":
        print("========== Search Book ==========")
        print("1. Search by Title")
        print("2. Search by Author")
        print("3. Search by ISBN")
        print("4. Search by Publish Year")
        choice = input("Choice ")
        if choice == "1":
            search_title = input("what title to search ")
            search_list = manager.search_by_title(search_title)
            for book in search_list:
                book.display_book()
        elif choice == "2":
            search_author = input("what author to search ")
            search_list = manager.search_by_author(search_author)
            for book in search_list:
                book.display_book()
        elif choice == "3":
            search_isbn = input("what isbn to search ")
            manager.search_by_isbn(int(search_isbn))
            if book:
                book.display_book()
            else:
                print("Book not found.")
        elif choice == "4":
            search_publish_year = input("what year to search ")
            search_list = manager.search_by_publish_year(
                int(search_publish_year)
                )
            for book in search_list:
                book.display_book()
        else:
            print("wrong input")
    elif choice == "4":
        print("========== Update Book ==========")
        entry_isbn = input("Please enter isbn to update: ")
        book = manager.search_by_isbn(int(entry_isbn))
        if not book:
            print("Book not found.")
        else:
            print("Here is the book information")
            book.display_book()
            looper = True
            while looper:
                print("========== Update ==========")
                print("1. Update Title")
                print("2. Update Author")
                print("3. Update ISBN")
                print("4. Update Publish Year")
                print("5. Update Availablity")
                print("6. Done Updating")
                choice = input("Choice: ")
                if choice == "1":
                    new_title = input("Please input the new title: ")
                    manager.update_title(book, new_title)
                elif choice == "2":
                    new_author = input("Please input the new author: ")
                    manager.update_author(book, new_author)
                elif choice == "3":
                    new_isbn = input("Please input the new isbn: ")
                    new_isbn = manager.get_valid_isbn(new_isbn)
                    manager.update_isbn(book, str(new_isbn))
                elif choice == "4":
                    new_publish_year = input(
                        "Please input the new publish year: "
                        )
                    new_publish_year = manager.get_valid_year(new_publish_year)
                    manager.update_publish_year(book, str(new_publish_year))
                elif choice == "5":
                    manager.update_availability(book)
                elif choice == "6":
                    print("Thanks for Updating")
                    looper = False
                else:
                    print("Invalid choice")
    elif choice == "5":
        print("========== Borrow Book ==========")
        entry_isbn = input("Please enter isbn to borrow: ")
        book = manager.search_by_isbn(int(entry_isbn))
        manager.borrow_book(book)
    elif choice == "6":
        print("========== Return Book ==========")
        entry_isbn = input("Please enter isbn to return: ")
        book = manager.search_by_isbn(int(entry_isbn))
        manager.return_book(book)
    elif choice == "7":
        print("========== Show All Books ==========")
        manager.show_all_books()
    elif choice == "8":
        print("========== Statistics ==========")
        print("1. Total number of books: ")
        print(manager.total_books())
        print("\n------------------------------")
        if not manager.books:
            print("List is empty")
            print("\n------------------------------")
        else:
            print("2. Newest book info: ")
            manager.newest_book().display_book()
            print("\n------------------------------")
            print("3. Oldest book info: ")
            manager.oldest_book().display_book()
            print("\n------------------------------")
            print("3. Total available book(s): ")
            print(manager.total_available_books())
            print("\n------------------------------")
            print("3. Total loaned book(s): ")
            print(manager.total_loaned_books())
            print("\n------------------------------")
    elif choice == "9":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
