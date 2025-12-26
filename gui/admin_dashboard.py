# gui/admin_dashboard.py

import tkinter as tk
from tkinter import ttk, messagebox
from session import Session
from services.admin_service import AdminService
from services.shared_service import (
    search_books,
    get_book_details,
    get_all_categories,
    search_books_filtered,
    search_books_by_publisher
)
from styles import COLORS, FONTS, HoverButton, ModernEntry, CardFrame, create_styled_text
from datetime import datetime


class AdminDashboard(tk.Frame):
    """Admin dashboard with modern dark theme."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg_dark'])
        self.app = app

        # Configure grid weights for proper resizing
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Create header
        self.create_header()

        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        # Create tabs
        self.create_books_tab()
        self.create_orders_tab()
        self.create_reports_tab()

        # Bind tab change event
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

    def on_tab_changed(self, event):
        """Refresh data when tab changes."""
        selected_tab = self.notebook.index(self.notebook.select())
        if selected_tab == 1:  # Orders tab
            self.refresh_orders()

    def create_header(self):
        """Create header with user info and logout."""
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=50)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)

        header_inner = tk.Frame(header, bg=COLORS['bg_medium'])
        header_inner.pack(fill="both", expand=True, padx=15, pady=8)

        # Logo and title
        title_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="📚 ADMIN DASHBOARD",
            font=('Segoe UI', 14, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        tk.Label(
            title_frame,
            text="  ADMIN",
            font=('Segoe UI', 8, 'bold'),
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary'],
            padx=6,
            pady=1
        ).pack(side="left", padx=10)

        # Right side
        right_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        right_frame.pack(side="right")

        tk.Label(
            right_frame,
            text=f"👤 {Session.get_full_name()}",
            font=('Segoe UI', 10),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left", padx=(0, 10))

        HoverButton(
            right_frame,
            text="LOGOUT",
            command=self.app.logout,
            bg=COLORS['accent_danger'],
            hover_bg='#ff6b81',
            padx=12,
            pady=4,
            font=('Segoe UI', 9, 'bold')
        ).pack(side="right")

    # ==================== BOOKS TAB ====================

    def create_books_tab(self):
        """Create books management tab."""
        books_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(books_frame, text="  📖 Books  ")

        # Configure grid
        books_frame.grid_rowconfigure(1, weight=1)
        books_frame.grid_columnconfigure(0, weight=1)
        books_frame.grid_columnconfigure(1, weight=1)

        # ===== TOP ROW: ADD & MODIFY =====
        top_frame = tk.Frame(books_frame, bg=COLORS['bg_dark'])
        top_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=5, pady=5)
        top_frame.grid_columnconfigure(0, weight=1)
        top_frame.grid_columnconfigure(1, weight=1)

        # ----- ADD BOOK CARD -----
        add_card = CardFrame(top_frame)
        add_card.grid(row=0, column=0, sticky="nsew", padx=(0, 3), pady=0)

        tk.Label(
            add_card, text="➕ Add New Book", font=('Segoe UI', 11, 'bold'),
            bg=COLORS['bg_card'], fg=COLORS['accent_primary']
        ).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 8))

        self.book_entries = {}
        add_fields = [
            ("ISBN:", "isbn", 0, 0), ("Title:", "title", 0, 2),
            ("Year:", "year", 1, 0), ("Price:", "price", 1, 2),
            ("Stock:", "stock", 2, 0), ("Threshold:", "threshold", 2, 2),
            ("Publisher ID:", "publisher_id", 3, 0), ("Author IDs:", "author_ids", 3, 2),
        ]

        for label, field, row, col in add_fields:
            tk.Label(add_card, text=label, font=('Segoe UI', 9), bg=COLORS['bg_card'],
                     fg=COLORS['text_secondary']).grid(row=row + 1, column=col, sticky="e", padx=(5, 2), pady=2)
            entry = ModernEntry(add_card, width=14)
            entry.grid(row=row + 1, column=col + 1, sticky="w", padx=(0, 10), pady=2, ipady=2)
            self.book_entries[field] = entry

        # Category
        tk.Label(add_card, text="Category:", font=('Segoe UI', 9), bg=COLORS['bg_card'],
                 fg=COLORS['text_secondary']).grid(row=5, column=0, sticky="e", padx=(5, 2), pady=2)
        self.category_var = tk.StringVar()
        categories = get_all_categories()
        cat_combo = ttk.Combobox(add_card, textvariable=self.category_var,
                                 values=categories, state="readonly", width=12)
        cat_combo.grid(row=5, column=1, sticky="w", pady=2)
        if categories:
            cat_combo.current(0)

        HoverButton(
            add_card, text="➕ ADD", command=self.add_book,
            bg=COLORS['accent_success'], hover_bg='#00e676', padx=15, pady=5
        ).grid(row=5, column=2, columnspan=2, pady=5)

        # ----- MODIFY BOOK CARD -----
        modify_card = CardFrame(top_frame)
        modify_card.grid(row=0, column=1, sticky="nsew", padx=(3, 0), pady=0)

        tk.Label(
            modify_card, text="📝 Modify Book", font=('Segoe UI', 11, 'bold'),
            bg=COLORS['bg_card'], fg=COLORS['accent_primary']
        ).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 8))

        # ISBN Search
        tk.Label(modify_card, text="Find ISBN:", font=('Segoe UI', 9), bg=COLORS['bg_card'],
                 fg=COLORS['text_secondary']).grid(row=1, column=0, sticky="e", padx=(5, 2))
        self.modify_isbn_entry = ModernEntry(modify_card, width=12)
        self.modify_isbn_entry.grid(row=1, column=1, sticky="w", padx=(0, 5), ipady=2)
        self.modify_isbn_entry.bind("<Return>", lambda e: self.find_book_to_modify())

        HoverButton(
            modify_card, text="🔍", command=self.find_book_to_modify,
            bg=COLORS['bg_light'], hover_bg=COLORS['border_light'], padx=8, pady=2
        ).grid(row=1, column=2, sticky="w")

        self.current_book_label = tk.Label(
            modify_card, text="", font=('Segoe UI', 8),
            bg=COLORS['bg_card'], fg=COLORS['text_muted']
        )
        self.current_book_label.grid(row=1, column=3, sticky="w", padx=5)

        # Modify fields
        self.modify_entries = {}
        modify_fields = [
            ("Title:", "Title", 2, 0), ("Year:", "PublicationYear", 2, 2),
            ("Price:", "Price", 3, 0), ("Stock:", "StockQuantity", 3, 2),
            ("Threshold:", "ThresholdQuantity", 4, 0), ("Publisher ID:", "PublisherID", 4, 2),
        ]

        for label, field, row, col in modify_fields:
            tk.Label(modify_card, text=label, font=('Segoe UI', 9), bg=COLORS['bg_card'],
                     fg=COLORS['text_secondary']).grid(row=row, column=col, sticky="e", padx=(5, 2), pady=2)
            entry = ModernEntry(modify_card, width=14)
            entry.grid(row=row, column=col + 1, sticky="w", padx=(0, 10), pady=2, ipady=2)
            self.modify_entries[field] = entry

        # Modify Category
        tk.Label(modify_card, text="Category:", font=('Segoe UI', 9), bg=COLORS['bg_card'],
                 fg=COLORS['text_secondary']).grid(row=5, column=0, sticky="e", padx=(5, 2), pady=2)
        self.modify_category_var = tk.StringVar()
        self.modify_cat_combo = ttk.Combobox(modify_card, textvariable=self.modify_category_var,
                                             values=categories, state="readonly", width=12)
        self.modify_cat_combo.grid(row=5, column=1, sticky="w", pady=2)

        HoverButton(
            modify_card, text="💾 SAVE", command=self.save_book_changes,
            bg=COLORS['accent_success'], hover_bg='#00e676', padx=15, pady=5
        ).grid(row=5, column=2, columnspan=2, pady=5)

        self.current_modify_isbn = None

        # ===== BOTTOM ROW: SEARCH RESULTS =====
        search_frame = CardFrame(books_frame)
        search_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=(0, 5))

        # Search header row
        search_header = tk.Frame(search_frame, bg=COLORS['bg_card'])
        search_header.pack(fill="x", pady=(0, 5))

        tk.Label(search_header, text="🔍", font=('Segoe UI', 12),
                 bg=COLORS['bg_card'], fg=COLORS['accent_primary']).pack(side="left")

        self.admin_search_entry = ModernEntry(search_header, width=20)
        self.admin_search_entry.pack(side="left", padx=(10, 5), ipady=3)
        self.admin_search_entry.bind("<Return>", lambda e: self.admin_search_books())

        HoverButton(search_header, text="SEARCH", command=self.admin_search_books,
                    padx=8, pady=3).pack(side="left", padx=2)

        HoverButton(search_header, text="ALL", command=self.show_all_books,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=8, pady=3).pack(side="left", padx=2)

        HoverButton(search_header, text="⚠️ LOW STOCK", command=self.show_low_stock,
                    bg=COLORS['accent_warning'], hover_bg='#ffca28',
                    fg=COLORS['text_dark'], padx=8, pady=3).pack(side="left", padx=2)

        # Filter row
        filter_row = tk.Frame(search_frame, bg=COLORS['bg_card'])
        filter_row.pack(fill="x", pady=(0, 8))

        tk.Label(filter_row, text="Category:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left")

        self.search_category_var = tk.StringVar(value="All")
        search_categories = ["All"] + get_all_categories()
        search_cat_combo = ttk.Combobox(filter_row, textvariable=self.search_category_var,
                                        values=search_categories, state="readonly", width=10)
        search_cat_combo.pack(side="left", padx=5)
        search_cat_combo.bind("<<ComboboxSelected>>", lambda e: self.admin_search_books())

        tk.Label(filter_row, text="Publisher:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left", padx=(15, 0))

        self.search_publisher_entry = ModernEntry(filter_row, width=15)
        self.search_publisher_entry.pack(side="left", padx=5, ipady=3)

        HoverButton(filter_row, text="FILTER", command=self.filter_by_publisher,
                    bg=COLORS['accent_secondary'], hover_bg='#0fb9aa',
                    padx=8, pady=3).pack(side="left", padx=5)

        # Hint
        tk.Label(filter_row, text="💡 Double-click to edit", font=('Segoe UI', 8),
                 bg=COLORS['bg_card'], fg=COLORS['text_muted']).pack(side="right")

        # Treeview - UPDATED COLUMNS with Year and Publisher
        tree_container = tk.Frame(search_frame, bg=COLORS['border'])
        tree_container.pack(fill="both", expand=True)

        columns = ("ISBN", "Title", "Author", "Category", "Year", "Publisher", "Price", "Stock", "Threshold")
        self.admin_books_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        self.admin_books_tree.heading("ISBN", text="ISBN")
        self.admin_books_tree.heading("Title", text="Title")
        self.admin_books_tree.heading("Author", text="Author")
        self.admin_books_tree.heading("Category", text="Category")
        self.admin_books_tree.heading("Year", text="Year")
        self.admin_books_tree.heading("Publisher", text="Publisher")
        self.admin_books_tree.heading("Price", text="Price")
        self.admin_books_tree.heading("Stock", text="Stock")
        self.admin_books_tree.heading("Threshold", text="Thresh")

        self.admin_books_tree.column("ISBN", width=90)
        self.admin_books_tree.column("Title", width=140)
        self.admin_books_tree.column("Author", width=100)
        self.admin_books_tree.column("Category", width=65)
        self.admin_books_tree.column("Year", width=45)
        self.admin_books_tree.column("Publisher", width=90)
        self.admin_books_tree.column("Price", width=55)
        self.admin_books_tree.column("Stock", width=45)
        self.admin_books_tree.column("Threshold", width=50)

        self.admin_books_tree.bind("<Double-1>", self.on_book_double_click)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.admin_books_tree.yview)
        self.admin_books_tree.configure(yscrollcommand=scrollbar.set)

        self.admin_books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def add_book(self):
        """Add a new book."""
        try:
            isbn = self.book_entries['isbn'].get().strip()
            title = self.book_entries['title'].get().strip()
            year = int(self.book_entries['year'].get().strip())
            price = float(self.book_entries['price'].get().strip())
            stock = int(self.book_entries['stock'].get().strip())
            threshold = int(self.book_entries['threshold'].get().strip())
            publisher_id = int(self.book_entries['publisher_id'].get().strip())
            author_ids_str = self.book_entries['author_ids'].get().strip()
            category = self.category_var.get()

            author_ids = [int(x.strip()) for x in author_ids_str.split(',')]

            if not all([isbn, title, category]):
                messagebox.showerror("Error", "Please fill in all required fields")
                return

            success, message = AdminService.add_book(
                isbn, title, year, price, category,
                stock, threshold, publisher_id, author_ids
            )

            if success:
                messagebox.showinfo("Success", "✅ " + message)
                for entry in self.book_entries.values():
                    entry.delete(0, tk.END)
                # Refresh the book list
                self.show_all_books()
            else:
                messagebox.showerror("Error", message)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def find_book_to_modify(self):
        """Find book details for modification."""
        isbn = self.modify_isbn_entry.get().strip()
        if not isbn:
            messagebox.showwarning("Warning", "Please enter an ISBN")
            return

        book = get_book_details(isbn)
        if book:
            self.current_modify_isbn = isbn
            title_display = book['Title'][:20] + "..." if len(book['Title']) > 20 else book['Title']
            self.current_book_label.config(text=f"✅ {title_display}", fg=COLORS['accent_success'])

            self.modify_entries['Title'].delete(0, tk.END)
            self.modify_entries['Title'].insert(0, book.get('Title', ''))

            self.modify_entries['PublicationYear'].delete(0, tk.END)
            self.modify_entries['PublicationYear'].insert(0, str(book.get('PublicationYear', '')))

            self.modify_entries['Price'].delete(0, tk.END)
            self.modify_entries['Price'].insert(0, str(book.get('Price', '')))

            self.modify_entries['StockQuantity'].delete(0, tk.END)
            self.modify_entries['StockQuantity'].insert(0, str(book.get('StockQuantity', '')))

            self.modify_entries['ThresholdQuantity'].delete(0, tk.END)
            self.modify_entries['ThresholdQuantity'].insert(0, str(book.get('ThresholdQuantity', '')))

            self.modify_entries['PublisherID'].delete(0, tk.END)
            self.modify_entries['PublisherID'].insert(0, str(book.get('PublisherID', '')))

            if book.get('Category'):
                self.modify_category_var.set(book['Category'])
        else:
            self.current_modify_isbn = None
            self.current_book_label.config(text="❌ Not found", fg=COLORS['accent_danger'])
            for entry in self.modify_entries.values():
                entry.delete(0, tk.END)
            self.modify_category_var.set('')

    def save_book_changes(self):
        """Save modifications to the book."""
        if not self.current_modify_isbn:
            messagebox.showwarning("Warning", "Please find a book first")
            return

        try:
            updates = {}

            title = self.modify_entries['Title'].get().strip()
            if title:
                updates['Title'] = title

            year_str = self.modify_entries['PublicationYear'].get().strip()
            if year_str:
                updates['PublicationYear'] = int(year_str)

            price_str = self.modify_entries['Price'].get().strip()
            if price_str:
                updates['Price'] = float(price_str)

            stock_str = self.modify_entries['StockQuantity'].get().strip()
            if stock_str:
                updates['StockQuantity'] = int(stock_str)

            threshold_str = self.modify_entries['ThresholdQuantity'].get().strip()
            if threshold_str:
                updates['ThresholdQuantity'] = int(threshold_str)

            publisher_str = self.modify_entries['PublisherID'].get().strip()
            if publisher_str:
                updates['PublisherID'] = int(publisher_str)

            category = self.modify_category_var.get()
            if category:
                updates['Category'] = category

            if not updates:
                messagebox.showwarning("Warning", "No changes to save")
                return

            success, message = AdminService.modify_book(self.current_modify_isbn, updates)

            if success:
                messagebox.showinfo("Success", "✅ " + message)
                self.find_book_to_modify()
                # Refresh the book list
                self.admin_search_books()
            else:
                messagebox.showerror("Error", message)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def on_book_double_click(self, event):
        """Handle double-click on book to load for editing."""
        selected = self.admin_books_tree.selection()
        if not selected:
            return

        item = self.admin_books_tree.item(selected[0])
        isbn = item['values'][0]

        self.modify_isbn_entry.delete(0, tk.END)
        self.modify_isbn_entry.insert(0, isbn)
        self.find_book_to_modify()

    def show_all_books(self):
        """Show all books without filters."""
        self.admin_search_entry.delete(0, tk.END)
        self.search_category_var.set("All")
        self.search_publisher_entry.delete(0, tk.END)
        books = search_books_filtered()
        self.display_admin_books(books)

    def admin_search_books(self):
        """Search books with category filter."""
        term = self.admin_search_entry.get().strip()
        category = self.search_category_var.get()

        books = search_books_filtered(
            search_term=term if term else None,
            category=category if category != "All" else None
        )
        self.display_admin_books(books)

        if not books:
            messagebox.showinfo("Search", "No books found matching your criteria")

    def filter_by_publisher(self):
        """Filter books by publisher name."""
        publisher = self.search_publisher_entry.get().strip()
        if not publisher:
            messagebox.showwarning("Warning", "Please enter a publisher name")
            return

        books = search_books_by_publisher(publisher)
        self.display_admin_books(books)

        if not books:
            messagebox.showinfo("Search", f"No books found from publisher '{publisher}'")

    def display_admin_books(self, books):
        """Display books in admin treeview with all columns."""
        # Clear existing items
        for item in self.admin_books_tree.get_children():
            self.admin_books_tree.delete(item)

        for book in books:
            # Check for low stock
            stock = book.get('StockQuantity', 0)
            # Get threshold - need to fetch it if not in search results
            threshold = book.get('ThresholdQuantity', 0)

            # If threshold not in results, we need to get it
            if threshold == 0 and stock > 0:
                # Try to get full book details for threshold
                full_book = get_book_details(book['ISBN'])
                if full_book:
                    threshold = full_book.get('ThresholdQuantity', 0)

            tags = ()
            if stock < threshold:
                tags = ('low_stock',)

            self.admin_books_tree.insert("", "end", values=(
                book.get('ISBN', ''),
                book.get('Title', ''),
                book.get('Authors', 'Unknown'),
                book.get('Category', 'N/A'),
                book.get('PublicationYear', 'N/A'),
                book.get('PublisherName', 'Unknown'),
                f"${book.get('Price', 0):.2f}",
                stock,
                threshold
            ), tags=tags)

        self.admin_books_tree.tag_configure('low_stock', background=COLORS['accent_danger'])

    def show_low_stock(self):
        """Show books below threshold."""
        low_stock = AdminService.get_low_stock_books()

        # Clear existing items
        for item in self.admin_books_tree.get_children():
            self.admin_books_tree.delete(item)

        for book in low_stock:
            self.admin_books_tree.insert("", "end", values=(
                book.get('ISBN', ''),
                book.get('Title', ''),
                book.get('Authors', 'Unknown'),
                book.get('Category', 'N/A'),
                book.get('PublicationYear', 'N/A'),
                book.get('PublisherName', 'Unknown'),
                f"${book.get('Price', 0):.2f}",
                book.get('StockQuantity', 0),
                book.get('ThresholdQuantity', 0)
            ), tags=('low_stock',))

        self.admin_books_tree.tag_configure('low_stock', background=COLORS['accent_danger'])

        if not low_stock:
            messagebox.showinfo("Low Stock", "✅ All books are well stocked!")

    # ==================== ORDERS TAB ====================

    def create_orders_tab(self):
        """Create orders tab."""
        orders_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(orders_frame, text="  📦 Orders  ")

        orders_frame.grid_rowconfigure(1, weight=1)
        orders_frame.grid_columnconfigure(0, weight=1)

        # Header
        header_frame = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))

        tk.Label(
            header_frame,
            text="📦 Pending Purchase Orders",
            font=('Segoe UI', 12, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        tk.Label(
            header_frame,
            text="Orders placed to publishers for restocking",
            font=('Segoe UI', 9),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack(side="left", padx=15)

        # Buttons on right
        HoverButton(
            header_frame, text="✅ CONFIRM SELECTED", command=self.confirm_order,
            bg=COLORS['accent_success'], hover_bg='#00e676', padx=12, pady=5
        ).pack(side="right", padx=(5, 0))

        HoverButton(
            header_frame, text="🔄 REFRESH", command=self.refresh_orders,
            bg=COLORS['bg_light'], hover_bg=COLORS['border_light'], padx=12, pady=5
        ).pack(side="right")

        # Treeview
        tree_frame = tk.Frame(orders_frame, bg=COLORS['border'])
        tree_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        columns = ("ID", "ISBN", "Title", "Qty", "Date", "Publisher")
        self.orders_tree = ttk.Treeview(tree_frame, columns=columns, show="headings")

        self.orders_tree.heading("ID", text="Order ID")
        self.orders_tree.heading("ISBN", text="ISBN")
        self.orders_tree.heading("Title", text="Book Title")
        self.orders_tree.heading("Qty", text="Qty")
        self.orders_tree.heading("Date", text="Date")
        self.orders_tree.heading("Publisher", text="Publisher")

        self.orders_tree.column("ID", width=60)
        self.orders_tree.column("ISBN", width=110)
        self.orders_tree.column("Title", width=200)
        self.orders_tree.column("Qty", width=50)
        self.orders_tree.column("Date", width=90)
        self.orders_tree.column("Publisher", width=150)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)

        self.orders_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def refresh_orders(self):
        """Refresh pending orders list."""
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)

        orders = AdminService.get_pending_purchase_orders()

        for order in orders:
            self.orders_tree.insert("", "end", values=(
                order['PurchaseOrderID'],
                order['ISBN'],
                order['Title'],
                order['Quantity'],
                order['Date'],
                order['PublisherName']
            ))

        if not orders:
            messagebox.showinfo("Orders", "📭 No pending orders")

    def confirm_order(self):
        """Confirm selected purchase order."""
        selected = self.orders_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an order to confirm")
            return

        item = self.orders_tree.item(selected[0])
        order_id = item['values'][0]

        if messagebox.askyesno("Confirm", f"Confirm order #{order_id}?\nThis will add stock to the book."):
            success, message = AdminService.confirm_purchase_order(order_id)

            if success:
                messagebox.showinfo("Success", "✅ " + message)
                self.refresh_orders()
            else:
                messagebox.showerror("Error", message)

    # ==================== REPORTS TAB ====================

    def create_reports_tab(self):
        """Create reports tab."""
        reports_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(reports_frame, text="  📊 Reports  ")

        reports_frame.grid_rowconfigure(1, weight=1)
        reports_frame.grid_columnconfigure(0, weight=1)

        # Top section: Report selection and parameters
        top_card = CardFrame(reports_frame)
        top_card.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        # Report selection header
        header_row = tk.Frame(top_card, bg=COLORS['bg_card'])
        header_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            header_row, text="📊 Select Report", font=('Segoe UI', 11, 'bold'),
            bg=COLORS['bg_card'], fg=COLORS['accent_primary']
        ).pack(side="left")

        # Parameters frame (on the right)
        self.params_frame = tk.Frame(header_row, bg=COLORS['bg_card'])
        self.params_frame.pack(side="right")

        HoverButton(
            header_row, text="📊 GENERATE", command=self.generate_report,
            padx=15, pady=5
        ).pack(side="right", padx=(0, 10))

        # Report buttons
        btn_frame = tk.Frame(top_card, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x")

        self.report_var = tk.StringVar(value="prev_month")

        report_buttons = [
            ("📅 Prev Month", "prev_month"),
            ("📆 Daily Sales", "daily_sales"),
            ("👥 Top Customers", "top_customers"),
            ("📚 Top Books", "top_books"),
            ("⚠️ Low Stock", "low_stock"),
            ("🔢 Book Orders", "book_order_count"),
        ]

        for text, value in report_buttons:
            btn = HoverButton(
                btn_frame, text=text,
                command=lambda v=value: self.select_report(v),
                bg=COLORS['accent_primary'] if value == "prev_month" else COLORS['bg_light'],
                hover_bg=COLORS['accent_hover'],
                padx=8, pady=4, font=('Segoe UI', 9)
            )
            btn.pack(side="left", padx=(0, 4))
            btn.report_value = value

        self.report_buttons = btn_frame.winfo_children()
        self.update_report_params()

        # Results section
        results_frame = tk.Frame(reports_frame, bg=COLORS['bg_dark'])
        results_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        results_frame.grid_rowconfigure(1, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)

        tk.Label(
            results_frame, text="📋 Report Results", font=('Segoe UI', 10, 'bold'),
            bg=COLORS['bg_dark'], fg=COLORS['text_primary']
        ).grid(row=0, column=0, sticky="nw", pady=(0, 5))

        text_frame = tk.Frame(results_frame, bg=COLORS['border'])
        text_frame.grid(row=1, column=0, sticky="nsew")

        self.report_text = create_styled_text(text_frame, height=20, width=80)
        scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=scrollbar.set)

        self.report_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def select_report(self, report_type):
        """Select report type and update UI."""
        self.report_var.set(report_type)

        for btn in self.report_buttons:
            if hasattr(btn, 'report_value'):
                if btn.report_value == report_type:
                    btn.configure(bg=COLORS['accent_primary'])
                    btn.default_bg = COLORS['accent_primary']
                else:
                    btn.configure(bg=COLORS['bg_light'])
                    btn.default_bg = COLORS['bg_light']

        self.update_report_params()

    def update_report_params(self):
        """Update parameter inputs based on selected report."""
        for widget in self.params_frame.winfo_children():
            widget.destroy()

        report_type = self.report_var.get()

        if report_type == "daily_sales":
            tk.Label(
                self.params_frame, text="Date:", font=('Segoe UI', 9),
                bg=COLORS['bg_card'], fg=COLORS['text_secondary']
            ).pack(side="left", padx=(0, 5))
            self.date_entry = ModernEntry(self.params_frame, width=12)
            self.date_entry.pack(side="left", ipady=2)
            self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

    def generate_report(self):
        """Generate selected report."""
        report_type = self.report_var.get()
        self.report_text.delete(1.0, tk.END)

        try:
            if report_type == "prev_month":
                result = AdminService.get_previous_month_sales()
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📅 PREVIOUS MONTH SALES REPORT\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")
                self.report_text.insert(tk.END, f"  💰 Total Revenue:   ${result.get('total_revenue', 0):.2f}\n")
                self.report_text.insert(tk.END, f"  📦 Total Orders:    {result.get('order_count', 0)}\n")

            elif report_type == "daily_sales":
                date = self.date_entry.get()
                results = AdminService.get_daily_sales(date)
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📆 DAILY SALES REPORT ({date})\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for order in results:
                        self.report_text.insert(tk.END, f"  🧾 Order #{order['OrderID']}\n")
                        self.report_text.insert(tk.END, f"     Customer: {order['FName']} {order['LName']}\n")
                        self.report_text.insert(tk.END,
                                                f"     Items: {order['ItemsCount']}  |  Total: ${order['TotalAmount']:.2f}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No sales on this date\n")

            elif report_type == "top_customers":
                results = AdminService.get_top_customers_last_3_months()
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  👥 TOP 5 CUSTOMERS (Last 3 Months)\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for i, c in enumerate(results, 1):
                        medal = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f"  {i}."
                        self.report_text.insert(tk.END, f"  {medal} {c['FName']} {c['LName']}\n")
                        self.report_text.insert(tk.END,
                                                f"      📧 {c['Email']}  |  📦 {c['number_of_orders']} orders  |  💰 ${c['total_spent']:.2f}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No customer data\n")

            elif report_type == "top_books":
                results = AdminService.get_top_10_books_3_months()
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📚 TOP 10 SELLING BOOKS (Last 3 Months)\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for i, book in enumerate(results, 1):
                        medal = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f"  {i}."
                        self.report_text.insert(tk.END, f"  {medal} {book['Title']}\n")
                        self.report_text.insert(tk.END,
                                                f"      ISBN: {book['ISBN']}  |  📦 Sold: {book['total_sold']}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No sales data\n")

            elif report_type == "low_stock":
                results = AdminService.get_low_stock_books()
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  ⚠️ LOW STOCK BOOKS\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for book in results:
                        self.report_text.insert(tk.END, f"  ⚠️ {book['Title']}\n")
                        self.report_text.insert(tk.END,
                                                f"      ISBN: {book['ISBN']}  |  Stock: {book['StockQuantity']}/{book['ThresholdQuantity']}  |  Need: {book['Needed']}\n\n")
                else:
                    self.report_text.insert(tk.END, "  ✅ All books are well stocked!\n")

            elif report_type == "book_order_count":
                results = AdminService.get_book_order_counts()
                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  🔢 BOOK ORDER COUNTS\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for book in results:
                        count = book['times_ordered']
                        icon = '🔥' if count >= 5 else '📖' if count >= 1 else '📕'
                        self.report_text.insert(tk.END, f"  {icon} {book['Title']}\n")
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}  |  📦 Ordered: {count} times\n\n")
                else:
                    self.report_text.insert(tk.END, "  No order data\n")

        except Exception as e:
            self.report_text.insert(tk.END, f"  ❌ Error: {str(e)}\n")