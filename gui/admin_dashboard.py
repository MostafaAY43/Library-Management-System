import tkinter as tk
from tkinter import ttk
from session import Session
from services.admin_service import AdminService
from services.shared_service import (
    get_book_details,
    get_all_categories,
    search_books_filtered,
    search_books_by_publisher
)
from styles import (
    COLORS, FONTS,
    HoverButton, ModernEntry, Tooltip, create_styled_text
)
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

        # Create main content area with notebook
        self.create_main_content()

        # Bind tab change event
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

    def on_tab_changed(self, event):
        """Refresh data when tab changes."""
        selected_tab = self.notebook.index(self.notebook.select())
        if selected_tab == 1:  # Orders tab
            self.refresh_orders()

    def create_header(self):
        """Create modern header with admin info and navigation."""
        # Main header container
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=65)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)

        # Inner container with padding
        header_inner = tk.Frame(header, bg=COLORS['bg_medium'])
        header_inner.pack(fill="both", expand=True, padx=20, pady=10)

        # ===== LEFT SIDE: Logo and title =====
        left_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        left_frame.pack(side="left", fill="y")

        # Logo with accent
        logo_frame = tk.Frame(left_frame, bg=COLORS['bg_medium'])
        logo_frame.pack(side="left")

        tk.Label(
            logo_frame,
            text="📚",
            font=('Segoe UI Emoji', 26),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        title_frame = tk.Frame(logo_frame, bg=COLORS['bg_medium'])
        title_frame.pack(side="left", padx=(12, 0))

        tk.Label(
            title_frame,
            text="ADMIN DASHBOARD",
            font=('Segoe UI', 17, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Manage your bookstore",
            font=FONTS['tiny'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_muted']
        ).pack(anchor="w")

        # Admin badge
        admin_badge_frame = tk.Frame(left_frame, bg=COLORS['bg_medium'])
        admin_badge_frame.pack(side="left", padx=(20, 0))

        admin_badge = tk.Label(
            admin_badge_frame,
            text="👑 ADMIN",
            font=FONTS['small_bold'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary'],
            padx=12,
            pady=4
        )
        admin_badge.pack()

        # ===== RIGHT SIDE: User info and actions =====
        right_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        right_frame.pack(side="right", fill="y")

        # User profile section
        user_frame = tk.Frame(right_frame, bg=COLORS['bg_medium'])
        user_frame.pack(side="left", padx=(0, 15))

        # User avatar placeholder
        avatar_frame = tk.Frame(
            user_frame,
            bg=COLORS['accent_tertiary'],
            width=40,
            height=40
        )
        avatar_frame.pack(side="left")
        avatar_frame.pack_propagate(False)

        # Get initials
        full_name = Session.get_full_name()
        initials = ''.join([n[0].upper() for n in full_name.split()[:2]]) if full_name else "A"

        tk.Label(
            avatar_frame,
            text=initials,
            font=FONTS['body_bold'],
            bg=COLORS['accent_tertiary'],
            fg=COLORS['text_dark']
        ).place(relx=0.5, rely=0.5, anchor="center")

        # User info
        user_info = tk.Frame(user_frame, bg=COLORS['bg_medium'])
        user_info.pack(side="left", padx=(10, 0))

        tk.Label(
            user_info,
            text=full_name,
            font=FONTS['body_bold'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            user_info,
            text="Administrator",
            font=FONTS['tiny'],
            bg=COLORS['bg_medium'],
            fg=COLORS['accent_tertiary']
        ).pack(anchor="w")

        # Separator
        sep = tk.Frame(right_frame, bg=COLORS['border'], width=1)
        sep.pack(side="left", fill="y", padx=15, pady=5)

        # Logout button
        logout_btn = HoverButton(
            right_frame,
            text="🚪 Logout",
            command=self.app.logout,
            bg=COLORS['accent_danger'],
            hover_bg='#f87171',
            fg=COLORS['text_primary'],
            font=FONTS['small_bold'],
            padx=15,
            pady=6
        )
        logout_btn.pack(side="right")
        Tooltip(logout_btn, "Sign out of your account")

    def create_main_content(self):
        """Create main content area with styled notebook."""
        # Content container
        content = tk.Frame(self, bg=COLORS['bg_dark'])
        content.grid(row=1, column=0, sticky="nsew", padx=15, pady=(10, 15))
        content.grid_rowconfigure(0, weight=1)
        content.grid_columnconfigure(0, weight=1)

        # Styled notebook
        self.notebook = ttk.Notebook(content)
        self.notebook.grid(row=0, column=0, sticky="nsew")

        # Create tabs
        self.create_books_tab()
        self.create_orders_tab()
        self.create_reports_tab()

    # ==================== BOOKS TAB ====================

    def create_books_tab(self):
        """Create books management tab."""
        books_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(books_frame, text="  📖 Book Management  ")

        # Configure grid
        books_frame.grid_rowconfigure(1, weight=1)
        books_frame.grid_columnconfigure(0, weight=1)
        books_frame.grid_columnconfigure(1, weight=1)

        # ===== TOP ROW: ADD & MODIFY CARDS =====
        top_frame = tk.Frame(books_frame, bg=COLORS['bg_dark'])
        top_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=5, pady=5)
        top_frame.grid_columnconfigure(0, weight=1)
        top_frame.grid_columnconfigure(1, weight=1)

        # ----- ADD BOOK CARD -----
        add_card = tk.Frame(
            top_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        add_card.grid(row=0, column=0, sticky="nsew", padx=(0, 5), pady=0)

        add_inner = tk.Frame(add_card, bg=COLORS['bg_card'])
        add_inner.pack(fill="both", expand=True, padx=20, pady=15)

        # Header
        add_header = tk.Frame(add_inner, bg=COLORS['bg_card'])
        add_header.pack(fill="x", pady=(0, 12))

        tk.Label(
            add_header,
            text="➕",
            font=('Segoe UI Emoji', 18),
            bg=COLORS['bg_card'],
            fg=COLORS['accent_success']
        ).pack(side="left")

        tk.Label(
            add_header,
            text="Add New Book",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_success']
        ).pack(side="left", padx=(8, 0))

        # Form fields grid
        add_form = tk.Frame(add_inner, bg=COLORS['bg_card'])
        add_form.pack(fill="x")

        self.book_entries = {}
        add_fields = [
            ("ISBN", "isbn", 0, 0),
            ("Title", "title", 0, 1),
            ("Year", "year", 1, 0),
            ("Price ($)", "price", 1, 1),
            ("Stock", "stock", 2, 0),
            ("Threshold", "threshold", 2, 1),
            ("Publisher ID", "publisher_id", 3, 0),
            ("Author IDs", "author_ids", 3, 1),
        ]

        for label, field, row, col in add_fields:
            frame = tk.Frame(add_form, bg=COLORS['bg_card'])
            frame.grid(row=row, column=col, sticky="ew", padx=5, pady=4)
            add_form.grid_columnconfigure(col, weight=1)

            tk.Label(
                frame,
                text=label,
                font=FONTS['small'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(anchor="w")

            entry = ModernEntry(frame, width=18)
            entry.pack(fill="x", ipady=4)
            self.book_entries[field] = entry

        # Category dropdown
        cat_frame = tk.Frame(add_form, bg=COLORS['bg_card'])
        cat_frame.grid(row=4, column=0, sticky="ew", padx=5, pady=4)

        tk.Label(
            cat_frame,
            text="Category",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w")

        self.category_var = tk.StringVar()
        categories = get_all_categories()
        cat_combo = ttk.Combobox(
            cat_frame,
            textvariable=self.category_var,
            values=categories,
            state="readonly",
            width=16,
            font=FONTS['small']
        )
        cat_combo.pack(fill="x", pady=(3, 0))
        if categories:
            cat_combo.current(0)

        # Add button
        btn_frame = tk.Frame(add_form, bg=COLORS['bg_card'])
        btn_frame.grid(row=4, column=1, sticky="se", padx=5, pady=4)

        HoverButton(
            btn_frame,
            text="➕ Add Book",
            command=self.add_book,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            font=FONTS['button'],
            padx=20,
            pady=8
        ).pack(side="right")

        # ----- MODIFY BOOK CARD -----
        modify_card = tk.Frame(
            top_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        modify_card.grid(row=0, column=1, sticky="nsew", padx=(5, 0), pady=0)

        modify_inner = tk.Frame(modify_card, bg=COLORS['bg_card'])
        modify_inner.pack(fill="both", expand=True, padx=20, pady=15)

        # Header
        modify_header = tk.Frame(modify_inner, bg=COLORS['bg_card'])
        modify_header.pack(fill="x", pady=(0, 12))

        tk.Label(
            modify_header,
            text="📝",
            font=('Segoe UI Emoji', 18),
            bg=COLORS['bg_card'],
            fg=COLORS['accent_info']
        ).pack(side="left")

        tk.Label(
            modify_header,
            text="Modify Book",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_info']
        ).pack(side="left", padx=(8, 0))

        # ISBN Search row
        search_row = tk.Frame(modify_inner, bg=COLORS['bg_card'])
        search_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            search_row,
            text="Find by ISBN:",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.modify_isbn_entry = ModernEntry(search_row, width=14)
        self.modify_isbn_entry.pack(side="left", padx=(8, 5), ipady=4)
        self.modify_isbn_entry.bind("<Return>", lambda e: self.find_book_to_modify())

        HoverButton(
            search_row,
            text="🔍",
            command=self.find_book_to_modify,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['accent_primary'],
            font=FONTS['body'],
            padx=10,
            pady=4
        ).pack(side="left")

        self.current_book_label = tk.Label(
            search_row,
            text="",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        )
        self.current_book_label.pack(side="left", padx=(10, 0))

        # Modify form grid
        modify_form = tk.Frame(modify_inner, bg=COLORS['bg_card'])
        modify_form.pack(fill="x")

        self.modify_entries = {}
        modify_fields = [
            ("Title", "Title", 0, 0),
            ("Year", "PublicationYear", 0, 1),
            ("Price ($)", "Price", 1, 0),
            ("Stock", "StockQuantity", 1, 1),
            ("Threshold", "ThresholdQuantity", 2, 0),
            ("Publisher ID", "PublisherID", 2, 1),
        ]

        for label, field, row, col in modify_fields:
            frame = tk.Frame(modify_form, bg=COLORS['bg_card'])
            frame.grid(row=row, column=col, sticky="ew", padx=5, pady=4)
            modify_form.grid_columnconfigure(col, weight=1)

            tk.Label(
                frame,
                text=label,
                font=FONTS['small'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(anchor="w")

            entry = ModernEntry(frame, width=18)
            entry.pack(fill="x", ipady=4)
            self.modify_entries[field] = entry

        # Modify category dropdown
        mod_cat_frame = tk.Frame(modify_form, bg=COLORS['bg_card'])
        mod_cat_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=4)

        tk.Label(
            mod_cat_frame,
            text="Category",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w")

        self.modify_category_var = tk.StringVar()
        self.modify_cat_combo = ttk.Combobox(
            mod_cat_frame,
            textvariable=self.modify_category_var,
            values=categories,
            state="readonly",
            width=16,
            font=FONTS['small']
        )
        self.modify_cat_combo.pack(fill="x", pady=(3, 0))

        # Save button
        mod_btn_frame = tk.Frame(modify_form, bg=COLORS['bg_card'])
        mod_btn_frame.grid(row=3, column=1, sticky="se", padx=5, pady=4)

        HoverButton(
            mod_btn_frame,
            text="💾 Save Changes",
            command=self.save_book_changes,
            bg=COLORS['accent_info'],
            hover_bg='#60a5fa',
            font=FONTS['button'],
            padx=15,
            pady=8
        ).pack(side="right")

        self.current_modify_isbn = None

        # ===== BOTTOM ROW: SEARCH RESULTS =====
        search_container = tk.Frame(books_frame, bg=COLORS['bg_dark'])
        search_container.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=(10, 5))
        search_container.grid_rowconfigure(1, weight=1)
        search_container.grid_columnconfigure(0, weight=1)

        # Search header
        search_header = tk.Frame(search_container, bg=COLORS['bg_dark'])
        search_header.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        # Left side: Title and search
        left_search = tk.Frame(search_header, bg=COLORS['bg_dark'])
        left_search.pack(side="left")

        tk.Label(
            left_search,
            text="📚 Book Inventory",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Search input
        search_input_frame = tk.Frame(
            left_search,
            bg=COLORS['input_bg'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        search_input_frame.pack(side="left", padx=(20, 0))

        tk.Label(
            search_input_frame,
            text="🔍",
            font=FONTS['small'],
            bg=COLORS['input_bg'],
            fg=COLORS['text_muted']
        ).pack(side="left", padx=(8, 0))

        self.admin_search_entry = tk.Entry(
            search_input_frame,
            font=FONTS['body'],
            bg=COLORS['input_bg'],
            fg=COLORS['text_primary'],
            bd=0,
            insertbackground=COLORS['accent_primary'],
            highlightthickness=0,
            width=20
        )
        self.admin_search_entry.pack(side="left", pady=8, padx=5)
        self.admin_search_entry.bind("<Return>", lambda e: self.admin_search_books())

        HoverButton(
            left_search,
            text="Search",
            command=self.admin_search_books,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left", padx=(5, 0))

        HoverButton(
            left_search,
            text="All",
            command=self.show_all_books,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left", padx=(5, 0))

        # Right side: Filters and actions
        right_search = tk.Frame(search_header, bg=COLORS['bg_dark'])
        right_search.pack(side="right")

        # Category filter
        tk.Label(
            right_search,
            text="Category:",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.search_category_var = tk.StringVar(value="All")
        search_categories = ["All"] + get_all_categories()
        search_cat_combo = ttk.Combobox(
            right_search,
            textvariable=self.search_category_var,
            values=search_categories,
            state="readonly",
            width=10,
            font=FONTS['small']
        )
        search_cat_combo.pack(side="left", padx=(5, 15))
        search_cat_combo.bind("<<ComboboxSelected>>", lambda e: self.admin_search_books())

        # Publisher filter
        tk.Label(
            right_search,
            text="Publisher:",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.search_publisher_entry = ModernEntry(right_search, width=12)
        self.search_publisher_entry.pack(side="left", padx=5, ipady=3)

        HoverButton(
            right_search,
            text="Filter",
            command=self.filter_by_publisher,
            bg=COLORS['accent_secondary'],
            hover_bg=COLORS['gradient_cyan_end'],
            font=FONTS['small_bold'],
            padx=10,
            pady=6
        ).pack(side="left", padx=(0, 15))

        # Low stock button
        HoverButton(
            right_search,
            text="⚠️ Low Stock",
            command=self.show_low_stock,
            bg=COLORS['accent_warning'],
            hover_bg='#fbbf24',
            fg=COLORS['text_dark'],
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left")

        # Hint
        tk.Label(
            search_header,
            text="💡 Double-click row to edit",
            font=FONTS['tiny'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack(side="right", padx=(0, 10))

        # Treeview container
        tree_container = tk.Frame(
            search_container,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        tree_container.grid(row=1, column=0, sticky="nsew")

        columns = ("ISBN", "Title", "Author", "Category", "Year", "Publisher", "Price", "Stock", "Threshold")
        self.admin_books_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        col_config = [
            ("ISBN", "ISBN", 100),
            ("Title", "Title", 180),
            ("Author", "Author", 120),
            ("Category", "Category", 80),
            ("Year", "Year", 50),
            ("Publisher", "Publisher", 110),
            ("Price", "Price", 70),
            ("Stock", "Stock", 50),
            ("Threshold", "Thresh", 50)
        ]

        for col_id, heading, width in col_config:
            self.admin_books_tree.heading(col_id, text=heading)
            self.admin_books_tree.column(col_id, width=width, minwidth=40)

        self.admin_books_tree.bind("<Double-1>", self.on_book_double_click)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.admin_books_tree.yview)
        self.admin_books_tree.configure(yscrollcommand=scrollbar.set)

        self.admin_books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Configure tags
        self.admin_books_tree.tag_configure('low_stock', background=COLORS['accent_danger'],
                                            foreground=COLORS['text_primary'])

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
                self._show_error_message("Please fill in all required fields")
                return

            success, message = AdminService.add_book(
                isbn, title, year, price, category,
                stock, threshold, publisher_id, author_ids
            )

            if success:
                self._show_success_message("Book added successfully!")
                for entry in self.book_entries.values():
                    entry.delete(0, tk.END)
                self.show_all_books()
            else:
                self._show_error_message(message)

        except ValueError:
            self._show_error_message("Please enter valid numeric values")

    def find_book_to_modify(self):
        """Find book details for modification."""
        isbn = self.modify_isbn_entry.get().strip()
        if not isbn:
            self._show_warning_message("Please enter an ISBN")
            return

        book = get_book_details(isbn)
        if book:
            self.current_modify_isbn = isbn
            title_display = book['Title'][:25] + "..." if len(book['Title']) > 25 else book['Title']
            self.current_book_label.config(
                text=f"✅ {title_display}",
                fg=COLORS['accent_success']
            )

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
            self.current_book_label.config(
                text="❌ Book not found",
                fg=COLORS['accent_danger']
            )
            for entry in self.modify_entries.values():
                entry.delete(0, tk.END)
            self.modify_category_var.set('')

    def save_book_changes(self):
        """Save modifications to the book."""
        if not self.current_modify_isbn:
            self._show_warning_message("Please find a book first")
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
                self._show_warning_message("No changes to save")
                return

            success, message = AdminService.modify_book(self.current_modify_isbn, updates)

            if success:
                self._show_success_message("Book updated successfully!")
                self.find_book_to_modify()
                self.admin_search_books()
            else:
                self._show_error_message(message)

        except ValueError:
            self._show_error_message("Please enter valid numeric values")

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
            self._show_info_message("No Results", "No books found matching your criteria")

    def filter_by_publisher(self):
        """Filter books by publisher name."""
        publisher = self.search_publisher_entry.get().strip()
        if not publisher:
            self._show_warning_message("Please enter a publisher name")
            return

        books = search_books_by_publisher(publisher)
        self.display_admin_books(books)

        if not books:
            self._show_info_message("No Results", f"No books found from publisher '{publisher}'")

    def display_admin_books(self, books):
        """Display books in admin treeview with all columns."""
        # Clear existing items
        for item in self.admin_books_tree.get_children():
            self.admin_books_tree.delete(item)

        for book in books:
            stock = book.get('StockQuantity', 0)
            threshold = book.get('ThresholdQuantity', 0)

            if threshold == 0 and stock > 0:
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

    def show_low_stock(self):
        """Show books below threshold."""
        low_stock = AdminService.get_low_stock_books()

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

        if not low_stock:
            self._show_success_message("All books are well stocked!")

    # ==================== ORDERS TAB ====================

    def create_orders_tab(self):
        """Create orders tab."""
        orders_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(orders_frame, text="  📦 Purchase Orders  ")

        orders_frame.grid_rowconfigure(1, weight=1)
        orders_frame.grid_columnconfigure(0, weight=1)

        # Header
        header_frame = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 10))

        # Title and description
        title_frame = tk.Frame(header_frame, bg=COLORS['bg_dark'])
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="📦 Pending Purchase Orders",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Orders placed to publishers for restocking inventory",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack(anchor="w")

        # Action buttons
        btn_frame = tk.Frame(header_frame, bg=COLORS['bg_dark'])
        btn_frame.pack(side="right")

        HoverButton(
            btn_frame,
            text="🔄 Refresh",
            command=self.refresh_orders,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['small_bold'],
            padx=15,
            pady=8
        ).pack(side="left", padx=(0, 10))

        HoverButton(
            btn_frame,
            text="✅ Confirm Selected",
            command=self.confirm_order,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            font=FONTS['button'],
            padx=20,
            pady=8
        ).pack(side="left")

        # Treeview
        tree_container = tk.Frame(
            orders_frame,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        tree_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        columns = ("ID", "ISBN", "Title", "Qty", "Date", "Publisher")
        self.orders_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        col_config = [
            ("ID", "Order ID", 80),
            ("ISBN", "ISBN", 120),
            ("Title", "Book Title", 250),
            ("Qty", "Quantity", 80),
            ("Date", "Date", 100),
            ("Publisher", "Publisher", 180)
        ]

        for col_id, heading, width in col_config:
            self.orders_tree.heading(col_id, text=heading)
            self.orders_tree.column(col_id, width=width, minwidth=50)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.orders_tree.yview)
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
                f"#{order['PurchaseOrderID']}",
                order['ISBN'],
                order['Title'],
                order['Quantity'],
                order['Date'],
                order['PublisherName']
            ))

        if not orders:
            self._show_info_message("No Orders", "📭 No pending purchase orders")

    def confirm_order(self):
        """Confirm selected purchase order."""
        selected = self.orders_tree.selection()
        if not selected:
            self._show_warning_message("Please select an order to confirm")
            return

        item = self.orders_tree.item(selected[0])
        order_id = item['values'][0].replace('#', '')

        if self._show_confirm_dialog(
                "Confirm Order",
                f"Confirm order #{order_id}?\nThis will add stock to the book inventory.",
                "📦"
        ):
            success, message = AdminService.confirm_purchase_order(int(order_id))

            if success:
                self._show_success_message("Order confirmed and stock updated!")
                self.refresh_orders()
            else:
                self._show_error_message(message)

    # ==================== REPORTS TAB ====================

    def create_reports_tab(self):
        """Create reports tab."""
        reports_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(reports_frame, text="  📊 Reports & Analytics  ")

        reports_frame.grid_rowconfigure(1, weight=1)
        reports_frame.grid_columnconfigure(0, weight=1)

        # ===== TOP: Report Selection =====
        selection_card = tk.Frame(
            reports_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        selection_card.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 10))

        selection_inner = tk.Frame(selection_card, bg=COLORS['bg_card'])
        selection_inner.pack(fill="x", padx=20, pady=15)

        # Header row
        header_row = tk.Frame(selection_inner, bg=COLORS['bg_card'])
        header_row.pack(fill="x", pady=(0, 15))

        tk.Label(
            header_row,
            text="📊",
            font=('Segoe UI Emoji', 20),
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(side="left")

        tk.Label(
            header_row,
            text="Generate Report",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_primary']
        ).pack(side="left", padx=(10, 0))

        # Parameters frame (dynamic)
        self.params_frame = tk.Frame(header_row, bg=COLORS['bg_card'])
        self.params_frame.pack(side="right", padx=(0, 10))

        HoverButton(
            header_row,
            text="📊 Generate Report",
            command=self.generate_report,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            font=FONTS['button'],
            padx=20,
            pady=8
        ).pack(side="right")

        # Report type buttons
        btn_frame = tk.Frame(selection_inner, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x")

        self.report_var = tk.StringVar(value="prev_month")

        report_buttons = [
            ("📅 Previous Month Sales", "prev_month", COLORS['accent_primary']),
            ("📆 Daily Sales", "daily_sales", COLORS['accent_info']),
            ("👥 Top Customers", "top_customers", COLORS['accent_success']),
            ("📚 Top Books", "top_books", COLORS['accent_tertiary']),
            ("⚠️ Low Stock Alert", "low_stock", COLORS['accent_warning']),
            ("🔢 Book Order Count", "book_order_count", COLORS['accent_secondary']),
        ]

        self.report_buttons_list = []
        for text, value, color in report_buttons:
            btn = HoverButton(
                btn_frame,
                text=text,
                command=lambda v=value: self.select_report(v),
                bg=color if value == "prev_month" else COLORS['bg_light'],
                hover_bg=color,
                font=FONTS['small_bold'],
                padx=12,
                pady=8
            )
            btn.pack(side="left", padx=(0, 8))
            btn.report_value = value
            btn.report_color = color
            self.report_buttons_list.append(btn)

        self.update_report_params()

        # ===== BOTTOM: Report Results =====
        results_frame = tk.Frame(reports_frame, bg=COLORS['bg_dark'])
        results_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        results_frame.grid_rowconfigure(1, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)

        # Results header
        results_header = tk.Frame(results_frame, bg=COLORS['bg_dark'])
        results_header.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        tk.Label(
            results_header,
            text="📋 Report Results",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Results text area
        text_container = tk.Frame(
            results_frame,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        text_container.grid(row=1, column=0, sticky="nsew")

        self.report_text = create_styled_text(text_container, height=20, width=90)
        scrollbar = ttk.Scrollbar(text_container, orient="vertical", command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=scrollbar.set)

        self.report_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Configure text tags for styling
        self.report_text.tag_configure('header', font=FONTS['heading_medium'], foreground=COLORS['accent_primary'])
        self.report_text.tag_configure('subheader', font=FONTS['body_bold'], foreground=COLORS['text_primary'])
        self.report_text.tag_configure('highlight', foreground=COLORS['accent_success'])
        self.report_text.tag_configure('warning', foreground=COLORS['accent_warning'])
        self.report_text.tag_configure('muted', foreground=COLORS['text_muted'])

    def select_report(self, report_type):
        """Select report type and update UI."""
        self.report_var.set(report_type)

        # Update button styles
        for btn in self.report_buttons_list:
            if hasattr(btn, 'report_value'):
                if btn.report_value == report_type:
                    btn.configure(bg=btn.report_color)
                    btn.default_bg = btn.report_color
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
                self.params_frame,
                text="Date:",
                font=FONTS['small'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(side="left", padx=(0, 5))

            self.date_entry = ModernEntry(self.params_frame, width=12)
            self.date_entry.pack(side="left", ipady=4)
            self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

    def generate_report(self):
        """Generate selected report."""
        report_type = self.report_var.get()
        self.report_text.delete(1.0, tk.END)

        try:
            if report_type == "prev_month":
                result = AdminService.get_previous_month_sales()
                self._insert_report_header("📅 PREVIOUS MONTH SALES REPORT")
                self.report_text.insert(tk.END, "\n\n")
                self.report_text.insert(tk.END, f"  💰 Total Revenue:     ", 'subheader')
                self.report_text.insert(tk.END, f"${result.get('total_revenue', 0):.2f}\n", 'highlight')
                self.report_text.insert(tk.END, f"  📦 Total Orders:      ", 'subheader')
                self.report_text.insert(tk.END, f"{result.get('order_count', 0)}\n", 'highlight')

            elif report_type == "daily_sales":
                date = self.date_entry.get()
                results = AdminService.get_daily_sales(date)
                self._insert_report_header(f"📆 DAILY SALES REPORT ({date})")
                self.report_text.insert(tk.END, "\n\n")

                if results:
                    for order in results:
                        self.report_text.insert(tk.END, f"  🧾 Order #{order['OrderID']}\n", 'subheader')
                        self.report_text.insert(tk.END, f"     Customer: {order['FName']} {order['LName']}\n")
                        self.report_text.insert(tk.END, f"     Items: {order['ItemsCount']}  |  Total: ", 'muted')
                        self.report_text.insert(tk.END, f"${order['TotalAmount']:.2f}\n\n", 'highlight')
                else:
                    self.report_text.insert(tk.END, "  No sales recorded on this date\n", 'muted')

            elif report_type == "top_customers":
                results = AdminService.get_top_customers_last_3_months()
                self._insert_report_header("👥 TOP 5 CUSTOMERS (Last 3 Months)")
                self.report_text.insert(tk.END, "\n\n")

                if results:
                    medals = ['🥇', '🥈', '🥉', '4️⃣', '5️⃣']
                    for i, c in enumerate(results):
                        medal = medals[i] if i < len(medals) else f"  {i + 1}."
                        self.report_text.insert(tk.END, f"  {medal} {c['FName']} {c['LName']}\n", 'subheader')
                        self.report_text.insert(tk.END, f"      📧 {c['Email']}\n", 'muted')
                        self.report_text.insert(tk.END, f"      📦 {c['number_of_orders']} orders  |  💰 ", 'muted')
                        self.report_text.insert(tk.END, f"${c['total_spent']:.2f}\n\n", 'highlight')
                else:
                    self.report_text.insert(tk.END, "  No customer data available\n", 'muted')

            elif report_type == "top_books":
                results = AdminService.get_top_10_books_3_months()
                self._insert_report_header("📚 TOP 10 SELLING BOOKS (Last 3 Months)")
                self.report_text.insert(tk.END, "\n\n")

                if results:
                    medals = ['🥇', '🥈', '🥉']
                    for i, book in enumerate(results):
                        medal = medals[i] if i < len(medals) else f"  {i + 1}."
                        self.report_text.insert(tk.END, f"  {medal} {book['Title']}\n", 'subheader')
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}  |  📦 Sold: ", 'muted')
                        self.report_text.insert(tk.END, f"{book['total_sold']}\n\n", 'highlight')
                else:
                    self.report_text.insert(tk.END, "  No sales data available\n", 'muted')

            elif report_type == "low_stock":
                results = AdminService.get_low_stock_books()
                self._insert_report_header("⚠️ LOW STOCK ALERT")
                self.report_text.insert(tk.END, "\n\n")

                if results:
                    for book in results:
                        self.report_text.insert(tk.END, f"  ⚠️ {book['Title']}\n", 'warning')
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}\n", 'muted')
                        self.report_text.insert(tk.END,
                                                f"      Stock: {book['StockQuantity']}/{book['ThresholdQuantity']}  |  Need: ",
                                                'muted')
                        self.report_text.insert(tk.END, f"{book['Needed']} units\n\n", 'warning')
                else:
                    self.report_text.insert(tk.END, "  ✅ All books are well stocked!\n", 'highlight')

            elif report_type == "book_order_count":
                results = AdminService.get_book_order_counts()
                self._insert_report_header("🔢 BOOK ORDER COUNTS")
                self.report_text.insert(tk.END, "\n\n")

                if results:
                    for book in results:
                        count = book['times_ordered']
                        icon = '🔥' if count >= 5 else '📖' if count >= 1 else '📕'
                        self.report_text.insert(tk.END, f"  {icon} {book['Title']}\n", 'subheader')
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}  |  📦 Ordered: ", 'muted')
                        self.report_text.insert(tk.END, f"{count} times\n\n", 'highlight')
                else:
                    self.report_text.insert(tk.END, "  No order data available\n", 'muted')

        except Exception as e:
            self.report_text.insert(tk.END, f"  ❌ Error generating report: {str(e)}\n", 'warning')

    def _insert_report_header(self, title):
        """Insert styled report header."""
        separator = "═" * 60
        self.report_text.insert(tk.END, f"\n  {separator}\n", 'muted')
        self.report_text.insert(tk.END, f"    {title}\n", 'header')
        self.report_text.insert(tk.END, f"  {separator}\n", 'muted')

    # ==================== DIALOG HELPERS ====================

    def _show_confirm_dialog(self, title, message, icon="❓"):
        """Show styled confirmation dialog."""
        result = [False]

        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=COLORS['bg_card'])
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()

        content = tk.Frame(dialog, bg=COLORS['bg_card'])
        content.pack(padx=30, pady=25)

        # Icon and title
        header = tk.Frame(content, bg=COLORS['bg_card'])
        header.pack(fill="x", pady=(0, 15))

        tk.Label(
            header,
            text=icon,
            font=('Segoe UI Emoji', 24),
            bg=COLORS['bg_card']
        ).pack(side="left")

        tk.Label(
            header,
            text=title,
            font=FONTS['heading_medium'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_primary']
        ).pack(side="left", padx=(10, 0))

        # Message
        tk.Label(
            content,
            text=message,
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary'],
            wraplength=300,
            justify="left"
        ).pack(pady=(0, 20))

        # Buttons
        btn_frame = tk.Frame(content, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x")

        def on_confirm():
            result[0] = True
            dialog.destroy()

        HoverButton(
            btn_frame,
            text="Yes",
            command=on_confirm,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            font=FONTS['button'],
            padx=25,
            pady=8
        ).pack(side="left", padx=(0, 10))

        HoverButton(
            btn_frame,
            text="No",
            command=dialog.destroy,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['button'],
            padx=25,
            pady=8
        ).pack(side="left")

        # Center
        dialog.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - dialog.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

        dialog.wait_window()
        return result[0]

    def _show_error_message(self, message):
        """Show styled error message."""
        self._show_message_dialog("Error", message, "❌", COLORS['accent_danger'])

    def _show_warning_message(self, message):
        """Show styled warning message."""
        self._show_message_dialog("Warning", message, "⚠️", COLORS['accent_warning'])

    def _show_success_message(self, message):
        """Show styled success message."""
        self._show_message_dialog("Success", message, "✅", COLORS['accent_success'])

    def _show_info_message(self, title, message):
        """Show styled info message."""
        self._show_message_dialog(title, message, "ℹ️", COLORS['accent_info'])

    def _show_message_dialog(self, title, message, icon, color):
        """Generic message dialog."""
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.configure(bg=COLORS['bg_card'])
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()

        content = tk.Frame(dialog, bg=COLORS['bg_card'])
        content.pack(padx=30, pady=25)

        # Header
        header = tk.Frame(content, bg=COLORS['bg_card'])
        header.pack(fill="x", pady=(0, 15))

        tk.Label(
            header,
            text=icon,
            font=('Segoe UI Emoji', 24),
            bg=COLORS['bg_card']
        ).pack(side="left")

        tk.Label(
            header,
            text=title,
            font=FONTS['heading_medium'],
            bg=COLORS['bg_card'],
            fg=color
        ).pack(side="left", padx=(10, 0))

        # Message
        tk.Label(
            content,
            text=message,
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_primary'],
            wraplength=300,
            justify="left"
        ).pack(pady=(0, 20))

        # OK button
        HoverButton(
            content,
            text="OK",
            command=dialog.destroy,
            bg=color,
            hover_bg=color,
            font=FONTS['button'],
            padx=30,
            pady=8
        ).pack()

        # Center
        dialog.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - dialog.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")