import tkinter as tk
from datetime import datetime, timedelta


# Backend: Library Management System
class Book:
    def __init__(self, book_id, book_name, publication_date, author, subject):
        self.book_id = book_id
        self.book_name = book_name
        self.publication_date = publication_date
        self.author = author
        self.subject = subject
        self.issued = False

    def display_availability(self):
        return "Available" if not self.issued else "Not available"

    def __str__(self):
        return (f"Book ID: {self.book_id}\n"
                f"Book Name: {self.book_name}\n"
                f"Publication Date: {self.publication_date}\n"
                f"Author: {self.author}\n"
                f"Subject: {self.subject}\n"
                f"Availability: {self.display_availability()}\n")


class LibraryAccount:
    def __init__(self, account_number, account_holder_name):
        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.books_issued = 0
        self.issued_books = {}

    def __str__(self):
        details = (f"Account Number: {self.account_number}\n"
                   f"Account Holder: {self.account_holder_name}\n"
                   f"Books Issued: {self.books_issued}\n")
        if self.issued_books:
            details += "Issued Books:\n"
            for book_id, due_date in self.issued_books.items():
                details += f"  - Book ID {book_id}: Due on {due_date}\n"
        else:
            details += "No books currently issued.\n"
        return details.strip()


class LMS:
    accounts = {}
    books = {}

    @classmethod
    def add_account(cls, account_number, account_holder_name):
        if account_number in cls.accounts:
            return "Account already exists."
        cls.accounts[account_number] = LibraryAccount(account_number, account_holder_name)
        return "Account added successfully."

    @classmethod
    def add_book(cls, book_id, book_name, publication_date, author, subject):
        if book_id in cls.books:
            return "Book already exists."
        cls.books[book_id] = Book(book_id, book_name, publication_date, author, subject)
        return "Book added successfully."

    @classmethod
    def display_accounts(cls):
        return [str(account) for account in cls.accounts.values()]

    @classmethod
    def display_books(cls):
        return [str(book) for book in cls.books.values()]


# Frontend: GUI with Tkinter
class LibraryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("900x600")

        # Header
        header = tk.Frame(root, height=50, bg='lightgreen')
        header.pack(fill='x')
        header_label = tk.Label(header, text="Library Management System", bg='lightgreen', font=("Arial", 18, "bold"))
        header_label.pack(pady=10)

        # Sidebar
        sidebar = tk.Frame(root, bg='red', width=150)
        sidebar.pack(fill='y', side='left')
        sidebar_label = tk.Label(sidebar, text="Menu", bg='red', font=("Arial", 14, "bold"), fg='white')
        sidebar_label.pack(pady=10)

        # Sidebar Buttons
        buttons = [
            ("View Books", self.show_books),
            ("View Accounts", self.show_accounts),
            ("Add Book", self.add_book),
            ("Add Account", self.add_account)
        ]
        for text, command in buttons:
            tk.Button(sidebar, text=text, bg='white', fg='black', command=command).pack(fill='x', padx=10, pady=5)

        # Main Section
        self.main_section = tk.Frame(root, bg='yellow')
        self.main_section.pack(fill='both', expand=True)

        # Initialize LMS data
        LMS.add_account(1, "Tanishq")
        LMS.add_account(2, "Rajesh")
        LMS.add_book(101, "Harry Potter", "2016-02-17", "J.K. Rowling", "Fiction")
        LMS.add_book(102, "Percy Jackson", "2012-08-20", "Rick Riordan", "Fiction")

    def clear_main_section(self):
        for widget in self.main_section.winfo_children():
            widget.destroy()

    def show_books(self):
        self.clear_main_section()
        tk.Label(self.main_section, text="Books in the Library", bg='yellow', font=("Arial", 16, "bold")).pack(pady=10)
        books = LMS.display_books()
        for book in books:
            tk.Label(self.main_section, text=book, bg='yellow', anchor="w", justify="left").pack(fill='x', padx=10, pady=5)

    def show_accounts(self):
        self.clear_main_section()
        tk.Label(self.main_section, text="Library Accounts", bg='yellow', font=("Arial", 16, "bold")).pack(pady=10)
        accounts = LMS.display_accounts()
        for account in accounts:
            tk.Label(self.main_section, text=account, bg='yellow', anchor="w", justify="left").pack(fill='x', padx=10, pady=5)

    def add_book(self):
        self.clear_main_section()
        tk.Label(self.main_section, text="Add New Book", bg='yellow', font=("Arial", 16, "bold")).pack(pady=10)

        # Input fields for book details
        labels = ["Book ID", "Book Name", "Publication Date", "Author", "Subject"]
        entries = {}
        for label in labels:
            tk.Label(self.main_section, text=label, bg='yellow').pack()
            entry = tk.Entry(self.main_section)
            entry.pack()
            entries[label] = entry

        def submit_book():
            book_id = int(entries["Book ID"].get())
            book_name = entries["Book Name"].get()
            publication_date = entries["Publication Date"].get()
            author = entries["Author"].get()
            subject = entries["Subject"].get()
            result = LMS.add_book(book_id, book_name, publication_date, author, subject)
            tk.Label(self.main_section, text=result, bg='yellow', fg='green').pack()

        tk.Button(self.main_section, text="Submit", command=submit_book).pack(pady=10)

    def add_account(self):
        self.clear_main_section()
        tk.Label(self.main_section, text="Add New Account", bg='yellow', font=("Arial", 16, "bold")).pack(pady=10)

        # Input fields for account details
        labels = ["Account Number", "Account Holder Name"]
        entries = {}
        for label in labels:
            tk.Label(self.main_section, text=label, bg='yellow').pack()
            entry = tk.Entry(self.main_section)
            entry.pack()
            entries[label] = entry

        def submit_account():
            acc_number = int(entries["Account Number"].get())
            acc_name = entries["Account Holder Name"].get()
            result = LMS.add_account(acc_number, acc_name)
            tk.Label(self.main_section, text=result, bg='yellow', fg='green').pack()

        tk.Button(self.main_section, text="Submit", command=submit_account).pack(pady=10)


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryGUI(root)
    root.mainloop()
