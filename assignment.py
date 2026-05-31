book_data = """
Artificial Intelligence: A Modern Approach, Stuart Russell, 2021
Python and Deep Learning, Aaron Courville, 2016
Python for Data Analysis, Wes McKinney, 2022
Hands-On Machine Learning, Aurélien Géron, 2022
Human Compatible: AI and the Problem of Control, Stuart Russell, 2019
Logic-Based Artificial Intelligence, Stuart Russell, 2000
Do the Right Thing: Studies in Limited Rationality, Stuart Russell, 1997
Computational Intelligence: A Logical Approach, Stuart Russell, 1998
Pattern Recognition and Machine Learning, Christopher M. Bishop, 2006
Introduction to Algorithms, Clifford Stein, 2022
Database System Concepts, Henry F. Korth, 2019
Clean Code, Robert C. Martin, 2008
Design Patterns, Ralph Johnson, 1994
Computer Networking: A Top-Down Approach, James F. Kurose, 2021
Clean Code, Robert C. Martin, 2008
"""

# Parse the book data into list of dicts
books = []
for line in book_data.strip().split('\n'):
    parts = line.rsplit(',', 2)
    if len(parts) == 3:
        books.append({
            'title': parts[0].strip(),
            'author': parts[1].strip(),
            'year': parts[2].strip()
        })

# ■■ Menu ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def show_menu():
    print("\n===== University Library Menu =====")
    print("1. Search book by title (author & year)")
    print("2. List all books published in 2021")
    print("3. List books by a specific author")
    print("4. Display all authors in CAPITALS with year")
    print("5. Extract unique publication years")
    print("6. Count of books per year with book names")
    print("7. Exit")
    print("====================================")

# ■■ Task 1: Search by title ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def search_by_title():
    title_input = input("Enter book title to search: ").strip().lower()
    found = False
    for book in books:
        if title_input in book['title'].lower():
            print(f"  Title  : {book['title']}")
            print(f"  Author : {book['author']}")
            print(f"  Year   : {book['year']}")
            found = True
    if not found:
        print("Book not found or author not available.")

# ■■ Task 2: Books published in 2021 ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def books_in_2021():
    print("\nBooks published in 2021:")
    result = [b['title'] for b in books if b['year'] == '2021']
    if result:
        for t in result:
            print(f"  - {t}")
    else:
        print("  No books found for 2021.")

# ■■ Task 3: Books by a specific author ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def books_by_author():
    author_input = input("Enter author name: ").strip().lower()
    print(f"\nBooks by '{author_input.title()}':")
    found = False
    for book in books:
        if author_input in book['author'].lower():
            print(f"  - {book['title']} ({book['year']})")
            found = True
    if not found:
        print("  No books found for this author.")

# ■■ Task 4: Authors in CAPITALS with year ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def authors_in_capitals():
    print("\nAuthor Names in CAPITALS with Year:")
    for book in books:
        print(f"  {book['author'].upper()} — {book['year']}")

# ■■ Task 5: Unique publication years ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def unique_years():
    years = sorted(set(book['year'] for book in books))
    print("\nUnique Publication Years:")
    print("  ", years)

# ■■ Task 6: Count & names of books per year ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
def books_per_year():
    year_dict = {}
    for book in books:
        year_dict.setdefault(book['year'], []).append(book['title'])
    print("\nBooks per Year:")
    for yr in sorted(year_dict):
        titles = year_dict[yr]
        print(f"\n  {yr} | Count: {len(titles)}")
        for t in titles:
            print(f"    - {t}")

# ■■ Main loop ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == '1':
            search_by_title()
        elif choice == '2':
            books_in_2021()
        elif choice == '3':
            books_by_author()
        elif choice == '4':
            authors_in_capitals()
        elif choice == '5':
            unique_years()
        elif choice == '6':
            books_per_year()
        elif choice == '7':
            print("Exiting... Happy Coding!")
            break
        else:
            print("Invalid choice. Please enter 1-7.")