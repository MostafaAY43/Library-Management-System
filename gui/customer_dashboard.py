import tkinter as tk
from tkinter import ttk
from session import Session
from services.customer_service import CustomerService
from services.shared_service import (
    get_book_details,
    get_all_categories,
    search_books_filtered,
    search_books_by_publisher,
    update_profile,
    verify_password
)
from styles import (
    COLORS, FONTS,
    HoverButton, ModernEntry, Badge, Tooltip
)


class CustomerDashboard(tk.Frame):
    """Customer dashboard with modern dark theme."""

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
        if selected_tab == 1:  # Cart tab
            self.refresh_cart()
        elif selected_tab == 2:  # Orders tab
            self.refresh_order_history()
        elif selected_tab == 3:  # Profile tab
            self.load_profile_data()

    def create_header(self):
        """Create modern header with user info and navigation."""
        # Main header container
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=60)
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
            font=('Segoe UI Emoji', 24),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        title_frame = tk.Frame(logo_frame, bg=COLORS['bg_medium'])
        title_frame.pack(side="left", padx=(10, 0))

        tk.Label(
            title_frame,
            text="BOOKSTORE",
            font=('Segoe UI', 16, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Your personal library",
            font=FONTS['tiny'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_muted']
        ).pack(anchor="w")

        # ===== RIGHT SIDE: User info and actions =====
        right_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        right_frame.pack(side="right", fill="y")

        # User profile section
        user_frame = tk.Frame(right_frame, bg=COLORS['bg_medium'])
        user_frame.pack(side="left", padx=(0, 15))

        # User avatar placeholder
        avatar_frame = tk.Frame(
            user_frame,
            bg=COLORS['accent_primary'],
            width=36,
            height=36
        )
        avatar_frame.pack(side="left")
        avatar_frame.pack_propagate(False)

        # Get initials
        full_name = Session.get_full_name()
        initials = ''.join([n[0].upper() for n in full_name.split()[:2]]) if full_name else "U"

        tk.Label(
            avatar_frame,
            text=initials,
            font=FONTS['body_bold'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary']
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
            text="Customer",
            font=FONTS['tiny'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_muted']
        ).pack(anchor="w")

        # Separator
        sep = tk.Frame(right_frame, bg=COLORS['border'], width=1)
        sep.pack(side="left", fill="y", padx=15, pady=5)

        # Logout button
        logout_btn = HoverButton(
            right_frame,
            text="🚪 Logout",
            command=self.handle_logout,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['accent_danger'],
            fg=COLORS['text_secondary'],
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
        self.create_browse_tab()
        self.create_cart_tab()
        self.create_orders_tab()
        self.create_profile_tab()

    def handle_logout(self):
        """Handle logout with cart clearing."""
        # Custom confirmation dialog
        if self._show_confirm_dialog(
                "Logout",
                "Are you sure you want to logout?\nYour cart will be cleared.",
                "🚪"
        ):
            CustomerService.clear_cart_on_logout(Session.get_user_id())
            Session.logout()
            self.app.show_login()

    # ==================== BROWSE TAB ====================

    def create_browse_tab(self):
        """Create book browsing tab."""
        browse_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(browse_frame, text="  🔍 Browse Books  ")

        # Configure grid
        browse_frame.grid_rowconfigure(1, weight=1)
        browse_frame.grid_columnconfigure(0, weight=1)

        # ===== SEARCH SECTION =====
        search_container = tk.Frame(browse_frame, bg=COLORS['bg_card'],
                                    highlightthickness=1,
                                    highlightbackground=COLORS['border'])
        search_container.grid(row=0, column=0, sticky="ew", padx=5, pady=(5, 10))

        search_inner = tk.Frame(search_container, bg=COLORS['bg_card'])
        search_inner.pack(fill="x", padx=20, pady=15)

        # Top row: Search bar
        search_row = tk.Frame(search_inner, bg=COLORS['bg_card'])
        search_row.pack(fill="x", pady=(0, 12))

        # Search icon and input
        search_input_frame = tk.Frame(search_row, bg=COLORS['input_bg'],
                                      highlightthickness=2,
                                      highlightbackground=COLORS['border'],
                                      highlightcolor=COLORS['accent_primary'])
        search_input_frame.pack(side="left", fill="x", expand=True)

        tk.Label(
            search_input_frame,
            text="🔍",
            font=FONTS['body'],
            bg=COLORS['input_bg'],
            fg=COLORS['text_muted']
        ).pack(side="left", padx=(12, 5))

        self.search_entry = tk.Entry(
            search_input_frame,
            font=FONTS['body'],
            bg=COLORS['input_bg'],
            fg=COLORS['text_primary'],
            bd=0,
            insertbackground=COLORS['accent_primary'],
            highlightthickness=0
        )
        self.search_entry.pack(side="left", fill="x", expand=True, pady=10, padx=(0, 10))
        self.search_entry.bind("<Return>", lambda e: self.perform_search())

        # Search buttons
        btn_frame = tk.Frame(search_row, bg=COLORS['bg_card'])
        btn_frame.pack(side="right", padx=(10, 0))

        HoverButton(
            btn_frame,
            text="Search",
            command=self.perform_search,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            font=FONTS['button'],
            padx=20,
            pady=8
        ).pack(side="left", padx=(0, 5))

        HoverButton(
            btn_frame,
            text="Show All",
            command=self.show_all_books,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['button'],
            padx=15,
            pady=8
        ).pack(side="left")

        # Bottom row: Filters and cart controls
        filter_row = tk.Frame(search_inner, bg=COLORS['bg_card'])
        filter_row.pack(fill="x")

        # Left side: Filters
        filters_left = tk.Frame(filter_row, bg=COLORS['bg_card'])
        filters_left.pack(side="left")

        # Category filter
        tk.Label(
            filters_left,
            text="Category:",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.category_filter_var = tk.StringVar(value="All")
        categories = ["All"] + get_all_categories()
        category_combo = ttk.Combobox(
            filters_left,
            textvariable=self.category_filter_var,
            values=categories,
            state="readonly",
            width=12,
            font=FONTS['small']
        )
        category_combo.pack(side="left", padx=(5, 15))
        category_combo.bind("<<ComboboxSelected>>", lambda e: self.perform_search())

        # Publisher filter
        tk.Label(
            filters_left,
            text="Publisher:",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.publisher_filter_entry = ModernEntry(filters_left, width=15)
        self.publisher_filter_entry.pack(side="left", padx=5, ipady=4)

        HoverButton(
            filters_left,
            text="Filter",
            command=self.filter_by_publisher,
            bg=COLORS['accent_secondary'],
            hover_bg=COLORS['gradient_cyan_end'],
            font=FONTS['small_bold'],
            padx=12,
            pady=5
        ).pack(side="left", padx=5)

        # Right side: Cart controls
        cart_controls = tk.Frame(filter_row, bg=COLORS['bg_card'])
        cart_controls.pack(side="right")

        tk.Label(
            cart_controls,
            text="Qty:",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left")

        self.quantity_var = tk.StringVar(value="1")
        quantity_spin = ttk.Spinbox(
            cart_controls,
            from_=1,
            to=99,
            width=4,
            textvariable=self.quantity_var,
            font=FONTS['small']
        )
        quantity_spin.pack(side="left", padx=5)

        HoverButton(
            cart_controls,
            text="🛒 Add to Cart",
            command=self.add_selected_to_cart,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            font=FONTS['small_bold'],
            padx=12,
            pady=5
        ).pack(side="left", padx=(5, 8))

        HoverButton(
            cart_controls,
            text="📖 Details",
            command=self.view_book_details,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['small_bold'],
            padx=12,
            pady=5
        ).pack(side="left")

        # ===== RESULTS TREEVIEW =====
        results_frame = tk.Frame(browse_frame, bg=COLORS['bg_dark'])
        results_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=(0, 5))
        results_frame.grid_rowconfigure(1, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)

        # Results header
        results_header = tk.Frame(results_frame, bg=COLORS['bg_dark'])
        results_header.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        tk.Label(
            results_header,
            text="📚 Available Books",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        self.results_count_label = tk.Label(
            results_header,
            text="",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        )
        self.results_count_label.pack(side="left", padx=(10, 0))

        # Treeview container with border
        tree_container = tk.Frame(
            results_frame,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        tree_container.grid(row=1, column=0, sticky="nsew")

        # Columns configuration
        columns = ("ISBN", "Title", "Author", "Category", "Year", "Publisher", "Price", "Stock")
        self.books_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        # Column headings and widths
        col_config = [
            ("ISBN", "ISBN", 100),
            ("Title", "Title", 200),
            ("Author", "Author", 130),
            ("Category", "Category", 80),
            ("Year", "Year", 50),
            ("Publisher", "Publisher", 120),
            ("Price", "Price", 70),
            ("Stock", "Stock", 50)
        ]

        for col_id, heading, width in col_config:
            self.books_tree.heading(col_id, text=heading)
            self.books_tree.column(col_id, width=width, minwidth=40)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=scrollbar.set)

        self.books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Double-click to view details
        self.books_tree.bind("<Double-1>", lambda e: self.view_book_details())

        # Configure tags
        self.books_tree.tag_configure('low_stock', foreground=COLORS['accent_warning'])
        self.books_tree.tag_configure('out_of_stock', foreground=COLORS['accent_danger'])

    def show_all_books(self):
        """Show all books without filters."""
        self.search_entry.delete(0, tk.END)
        self.category_filter_var.set("All")
        self.publisher_filter_entry.delete(0, tk.END)
        books = search_books_filtered()
        self.display_books(books)

    def perform_search(self):
        """Search books with category filter."""
        term = self.search_entry.get().strip()
        category = self.category_filter_var.get()

        books = search_books_filtered(
            search_term=term if term else None,
            category=category if category != "All" else None
        )
        self.display_books(books)

        if not books:
            self._show_info_message("No Results", "No books found matching your criteria.")

    def filter_by_publisher(self):
        """Filter books by publisher name."""
        publisher = self.publisher_filter_entry.get().strip()
        if not publisher:
            self._show_warning_message("Please enter a publisher name")
            return

        books = search_books_by_publisher(publisher)
        self.display_books(books)

        if not books:
            self._show_info_message("No Results", f"No books found from publisher '{publisher}'")

    def display_books(self, books):
        """Display books in treeview."""
        # Clear existing items
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)

        for book in books:
            stock = book.get('StockQuantity', 0)
            tags = ()

            if stock == 0:
                tags = ('out_of_stock',)
            elif stock < 5:
                tags = ('low_stock',)

            self.books_tree.insert("", "end", values=(
                book['ISBN'],
                book['Title'],
                book.get('Authors', 'Unknown'),
                book['Category'],
                book.get('PublicationYear', 'N/A'),
                book.get('PublisherName', 'Unknown'),
                f"${book['Price']:.2f}",
                stock
            ), tags=tags)

        # Update results count
        count = len(books)
        self.results_count_label.config(
            text=f"({count} book{'s' if count != 1 else ''} found)"
        )

    def add_selected_to_cart(self):
        """Add selected book to cart."""
        selected = self.books_tree.selection()
        if not selected:
            self._show_warning_message("Please select a book first")
            return

        item = self.books_tree.item(selected[0])
        isbn = item['values'][0]
        title = item['values'][1]
        stock = item['values'][7]

        if stock == 0:
            self._show_warning_message("This book is out of stock")
            return

        try:
            quantity = int(self.quantity_var.get())
            if quantity <= 0:
                raise ValueError()
        except ValueError:
            self._show_error_message("Please enter a valid quantity")
            return

        success, message = CustomerService.add_to_cart(Session.get_user_id(), isbn, quantity)

        if success:
            self._show_success_toast(f"Added {quantity}x '{title}' to cart")
            self.quantity_var.set("1")
        else:
            self._show_error_message(message)

    def view_book_details(self):
        """Show book details in styled popup."""
        selected = self.books_tree.selection()
        if not selected:
            self._show_warning_message("Please select a book first")
            return

        item = self.books_tree.item(selected[0])
        isbn = item['values'][0]

        book = get_book_details(isbn)
        if not book:
            self._show_error_message("Could not load book details")
            return

        # Create details window
        details_window = tk.Toplevel(self)
        details_window.title("Book Details")
        details_window.configure(bg=COLORS['bg_dark'])
        details_window.resizable(False, False)
        details_window.transient(self)
        details_window.grab_set()

        # Content
        content = tk.Frame(details_window, bg=COLORS['bg_dark'])
        content.pack(padx=30, pady=25)

        # Header with book icon
        header = tk.Frame(content, bg=COLORS['bg_dark'])
        header.pack(fill="x", pady=(0, 20))

        tk.Label(
            header,
            text="📖",
            font=('Segoe UI Emoji', 36),
            bg=COLORS['bg_dark'],
            fg=COLORS['accent_primary']
        ).pack(side="left")

        title_frame = tk.Frame(header, bg=COLORS['bg_dark'])
        title_frame.pack(side="left", padx=(15, 0), fill="x", expand=True)

        tk.Label(
            title_frame,
            text=book['Title'],
            font=FONTS['heading_medium'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary'],
            wraplength=300,
            justify="left"
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text=f"by {book.get('AuthorNames', 'Unknown')}",
            font=FONTS['body'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w")

        # Details card
        details_card = tk.Frame(
            content,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        details_card.pack(fill="x", pady=(0, 20))

        details_inner = tk.Frame(details_card, bg=COLORS['bg_card'])
        details_inner.pack(padx=20, pady=15)

        # Details grid
        details = [
            ("ISBN", book['ISBN']),
            ("Publisher", book['PublisherName']),
            ("Year", book['PublicationYear']),
            ("Category", book['Category']),
        ]

        for i, (label, value) in enumerate(details):
            row = tk.Frame(details_inner, bg=COLORS['bg_card'])
            row.pack(fill="x", pady=3)

            tk.Label(
                row,
                text=f"{label}:",
                font=FONTS['small_bold'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_muted'],
                width=10,
                anchor="e"
            ).pack(side="left")

            tk.Label(
                row,
                text=str(value),
                font=FONTS['body'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_primary']
            ).pack(side="left", padx=(10, 0))

        # Price and stock section
        price_frame = tk.Frame(content, bg=COLORS['bg_dark'])
        price_frame.pack(fill="x")

        # Price
        price_box = tk.Frame(
            price_frame,
            bg=COLORS['accent_primary'],
            padx=15,
            pady=10
        )
        price_box.pack(side="left")

        tk.Label(
            price_box,
            text=f"${book['Price']:.2f}",
            font=FONTS['heading'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary']
        ).pack()

        # Stock status
        stock = book['StockQuantity']
        stock_color = COLORS['accent_success'] if stock > 5 else COLORS['accent_warning'] if stock > 0 else COLORS[
            'accent_danger']
        stock_text = f"In Stock: {stock}" if stock > 0 else "Out of Stock"

        stock_box = tk.Frame(
            price_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=stock_color
        )
        stock_box.pack(side="left", padx=(15, 0))

        tk.Label(
            stock_box,
            text=f"📦 {stock_text}",
            font=FONTS['body_bold'],
            bg=COLORS['bg_card'],
            fg=stock_color,
            padx=15,
            pady=10
        ).pack()

        # Close button
        HoverButton(
            content,
            text="Close",
            command=details_window.destroy,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['button'],
            padx=30,
            pady=8
        ).pack(pady=(20, 0))

        # Center window
        details_window.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - details_window.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - details_window.winfo_height()) // 2
        details_window.geometry(f"+{x}+{y}")

    # ==================== CART TAB ====================

    def create_cart_tab(self):
        """Create shopping cart tab."""
        cart_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(cart_frame, text="  🛒 Shopping Cart  ")

        # Configure grid
        cart_frame.grid_rowconfigure(0, weight=1)
        cart_frame.grid_columnconfigure(0, weight=1)

        # Main container
        main_container = tk.Frame(cart_frame, bg=COLORS['bg_dark'])
        main_container.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        main_container.grid_rowconfigure(0, weight=1)
        main_container.grid_columnconfigure(0, weight=1)

        # ===== CART ITEMS SECTION =====
        items_frame = tk.Frame(main_container, bg=COLORS['bg_dark'])
        items_frame.grid(row=0, column=0, sticky="nsew")
        items_frame.grid_rowconfigure(1, weight=1)
        items_frame.grid_columnconfigure(0, weight=1)

        # Header row
        header_row = tk.Frame(items_frame, bg=COLORS['bg_dark'])
        header_row.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        # Title and item count
        title_frame = tk.Frame(header_row, bg=COLORS['bg_dark'])
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="🛒 Your Shopping Cart",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        self.cart_count_badge = Badge(title_frame, "0 items", variant='default')
        self.cart_count_badge.pack(side="left", padx=(10, 0))

        # Cart total - prominent display
        self.total_frame = tk.Frame(
            header_row,
            bg=COLORS['accent_primary'],
            padx=20,
            pady=8
        )
        self.total_frame.pack(side="right")

        tk.Label(
            self.total_frame,
            text="Total:",
            font=FONTS['body'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        self.total_label = tk.Label(
            self.total_frame,
            text="$0.00",
            font=FONTS['heading_medium'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary']
        )
        self.total_label.pack(side="left", padx=(8, 0))

        # Action buttons
        actions_frame = tk.Frame(header_row, bg=COLORS['bg_dark'])
        actions_frame.pack(side="right", padx=(0, 15))

        HoverButton(
            actions_frame,
            text="🔄 Refresh",
            command=self.refresh_cart,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left", padx=(0, 5))

        HoverButton(
            actions_frame,
            text="❌ Remove",
            command=self.remove_selected_from_cart,
            bg=COLORS['accent_danger'],
            hover_bg='#f87171',
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left", padx=(0, 5))

        HoverButton(
            actions_frame,
            text="🗑️ Clear All",
            command=self.clear_entire_cart,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['accent_warning'],
            font=FONTS['small_bold'],
            padx=12,
            pady=6
        ).pack(side="left")

        # Treeview container
        tree_container = tk.Frame(
            items_frame,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        tree_container.grid(row=1, column=0, sticky="nsew")

        # Cart treeview
        columns = ("ISBN", "Title", "Price", "Qty", "Subtotal")
        self.cart_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        col_config = [
            ("ISBN", "ISBN", 120),
            ("Title", "Book Title", 300),
            ("Price", "Price", 100),
            ("Qty", "Quantity", 80),
            ("Subtotal", "Subtotal", 100)
        ]

        for col_id, heading, width in col_config:
            self.cart_tree.heading(col_id, text=heading)
            self.cart_tree.column(col_id, width=width, minwidth=50)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=scrollbar.set)

        self.cart_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ===== CHECKOUT SECTION =====
        checkout_container = tk.Frame(
            main_container,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        checkout_container.grid(row=1, column=0, sticky="ew", pady=(15, 0))

        checkout_inner = tk.Frame(checkout_container, bg=COLORS['bg_card'])
        checkout_inner.pack(fill="x", padx=25, pady=20)

        # Header
        tk.Label(
            checkout_inner,
            text="💳 Payment Details",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Payment form
        form_frame = tk.Frame(checkout_inner, bg=COLORS['bg_card'])
        form_frame.pack(fill="x")

        # Card number
        card_frame = tk.Frame(form_frame, bg=COLORS['bg_card'])
        card_frame.pack(side="left", padx=(0, 20))

        tk.Label(
            card_frame,
            text="Card Number",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        self.card_number_entry = ModernEntry(card_frame, width=20)
        self.card_number_entry.pack(ipady=6)

        # Expiry
        expiry_frame = tk.Frame(form_frame, bg=COLORS['bg_card'])
        expiry_frame.pack(side="left", padx=(0, 20))

        tk.Label(
            expiry_frame,
            text="Expiry (MM/YY)",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        self.expiry_entry = ModernEntry(expiry_frame, width=10)
        self.expiry_entry.pack(ipady=6)

        # CVV
        cvv_frame = tk.Frame(form_frame, bg=COLORS['bg_card'])
        cvv_frame.pack(side="left", padx=(0, 30))

        tk.Label(
            cvv_frame,
            text="CVV",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        self.cvv_entry = ModernEntry(cvv_frame, width=6, show="●")
        self.cvv_entry.pack(ipady=6)

        # Checkout button
        HoverButton(
            form_frame,
            text="💳 Complete Purchase",
            command=self.checkout,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            font=FONTS['button_large'],
            padx=25,
            pady=12
        ).pack(side="right")

    def refresh_cart(self):
        """Refresh cart display."""
        # Clear existing items
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)

        cart_items = CustomerService.get_cart(Session.get_user_id())

        total = 0
        for item in cart_items:
            subtotal = float(item['Subtotal'])
            total += subtotal

            self.cart_tree.insert("", "end", values=(
                item['ISBN'],
                item['Title'],
                f"${item['Price']:.2f}",
                item['Quantity'],
                f"${subtotal:.2f}"
            ))

        # Update displays
        self.total_label.config(text=f"${total:.2f}")
        self.cart_count_badge.config(text=f"{len(cart_items)} item{'s' if len(cart_items) != 1 else ''}")

    def remove_selected_from_cart(self):
        """Remove selected item from cart."""
        selected = self.cart_tree.selection()
        if not selected:
            self._show_warning_message("Please select an item to remove")
            return

        item = self.cart_tree.item(selected[0])
        isbn = item['values'][0]
        title = item['values'][1]

        if self._show_confirm_dialog("Remove Item", f"Remove '{title}' from cart?", "🗑️"):
            success, message = CustomerService.remove_from_cart(Session.get_user_id(), isbn)
            if success:
                self.refresh_cart()
                self._show_success_toast("Item removed from cart")
            else:
                self._show_error_message(message)

    def clear_entire_cart(self):
        """Clear all items from cart."""
        if self._show_confirm_dialog("Clear Cart", "Remove ALL items from your cart?", "🗑️"):
            success, message = CustomerService.clear_cart_on_logout(Session.get_user_id())
            if success:
                self.refresh_cart()
                self._show_success_toast("Cart cleared")
            else:
                self._show_error_message(message)

    def checkout(self):
        """Process checkout."""
        card_number = self.card_number_entry.get().strip()
        expiry = self.expiry_entry.get().strip()
        cvv = self.cvv_entry.get().strip()

        if not all([card_number, expiry, cvv]):
            self._show_error_message("Please fill in all payment details")
            return

        if not card_number.isdigit() or len(card_number) != 16:
            self._show_error_message("Card number must be 16 digits")
            return

        cart_items = CustomerService.get_cart(Session.get_user_id())
        if not cart_items:
            self._show_error_message("Your cart is empty")
            return

        if self._show_confirm_dialog("Confirm Purchase", "Complete this purchase?", "💳"):
            success, order_id, message = CustomerService.checkout(
                Session.get_user_id(), card_number, expiry, cvv
            )

            if success:
                self._show_order_success(order_id)
                self.card_number_entry.delete(0, tk.END)
                self.expiry_entry.delete(0, tk.END)
                self.cvv_entry.delete(0, tk.END)
                self.refresh_cart()
            else:
                self._show_error_message(message)

    def _show_order_success(self, order_id):
        """Show order success dialog."""
        success_window = tk.Toplevel(self)
        success_window.title("Order Placed!")
        success_window.configure(bg=COLORS['bg_dark'])
        success_window.resizable(False, False)
        success_window.transient(self)
        success_window.grab_set()

        content = tk.Frame(success_window, bg=COLORS['bg_dark'])
        content.pack(padx=40, pady=30)

        # Success icon
        tk.Label(
            content,
            text="🎉",
            font=('Segoe UI Emoji', 48),
            bg=COLORS['bg_dark']
        ).pack(pady=(0, 15))

        tk.Label(
            content,
            text="Order Placed Successfully!",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_dark'],
            fg=COLORS['accent_success']
        ).pack()

        tk.Label(
            content,
            text=f"Order ID: #{order_id}",
            font=FONTS['body_large'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(pady=(10, 5))

        tk.Label(
            content,
            text="Thank you for your purchase!",
            font=FONTS['body'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        ).pack()

        HoverButton(
            content,
            text="Continue Shopping",
            command=success_window.destroy,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            font=FONTS['button'],
            padx=25,
            pady=10
        ).pack(pady=(25, 0))

        # Center
        success_window.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - success_window.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - success_window.winfo_height()) // 2
        success_window.geometry(f"+{x}+{y}")

    # ==================== ORDERS TAB ====================

    def create_orders_tab(self):
        """Create order history tab."""
        orders_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(orders_frame, text="  📋 Order History  ")

        orders_frame.grid_rowconfigure(1, weight=1)
        orders_frame.grid_columnconfigure(0, weight=1)

        # Header
        header_row = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        header_row.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 10))

        tk.Label(
            header_row,
            text="📋 Your Order History",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        HoverButton(
            header_row,
            text="🔄 Refresh",
            command=self.refresh_order_history,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['small_bold'],
            padx=15,
            pady=6
        ).pack(side="right")

        # Treeview
        tree_container = tk.Frame(
            orders_frame,
            bg=COLORS['border'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        tree_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        columns = ("OrderID", "Date", "ISBN", "Title", "Qty", "Price", "Total")
        self.orders_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        col_config = [
            ("OrderID", "Order #", 70),
            ("Date", "Date", 100),
            ("ISBN", "ISBN", 110),
            ("Title", "Book Title", 200),
            ("Qty", "Qty", 50),
            ("Price", "Price", 80),
            ("Total", "Order Total", 100)
        ]

        for col_id, heading, width in col_config:
            self.orders_tree.heading(col_id, text=heading)
            self.orders_tree.column(col_id, width=width, minwidth=40)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)

        self.orders_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def refresh_order_history(self):
        """Refresh order history display."""
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)

        orders = CustomerService.get_order_history(Session.get_user_id())

        for order in orders:
            self.orders_tree.insert("", "end", values=(
                f"#{order['OrderID']}",
                order['Date'],
                order['ISBN'],
                order['Title'],
                order['Quantity'],
                f"${order['PriceAtPurchase']:.2f}",
                f"${order['TotalAmount']:.2f}"
            ))

    # ==================== PROFILE TAB ====================

    def create_profile_tab(self):
        """Create profile editing tab."""
        profile_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(profile_frame, text="  👤 Profile  ")

        profile_frame.grid_rowconfigure(0, weight=1)
        profile_frame.grid_columnconfigure(0, weight=1)

        # Scrollable container
        canvas = tk.Canvas(profile_frame, bg=COLORS['bg_dark'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(profile_frame, orient="vertical", command=canvas.yview)

        scrollable_frame = tk.Frame(canvas, bg=COLORS['bg_dark'])
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        scrollbar.grid(row=0, column=1, sticky="ns")

        # ===== PROFILE HEADER =====
        header_card = tk.Frame(
            scrollable_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        header_card.pack(fill="x", pady=(0, 15))

        header_inner = tk.Frame(header_card, bg=COLORS['bg_card'])
        header_inner.pack(fill="x", padx=25, pady=20)

        # Avatar
        avatar_frame = tk.Frame(
            header_inner,
            bg=COLORS['accent_primary'],
            width=60,
            height=60
        )
        avatar_frame.pack(side="left")
        avatar_frame.pack_propagate(False)

        full_name = Session.get_full_name()
        initials = ''.join([n[0].upper() for n in full_name.split()[:2]]) if full_name else "U"

        tk.Label(
            avatar_frame,
            text=initials,
            font=FONTS['heading'],
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary']
        ).place(relx=0.5, rely=0.5, anchor="center")

        # Name and email
        info_frame = tk.Frame(header_inner, bg=COLORS['bg_card'])
        info_frame.pack(side="left", padx=(20, 0))

        tk.Label(
            info_frame,
            text=full_name,
            font=FONTS['heading_medium'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            info_frame,
            text="Customer Account",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        ).pack(anchor="w")

        # ===== PERSONAL INFO SECTION =====
        info_card = tk.Frame(
            scrollable_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        info_card.pack(fill="x", pady=(0, 15))

        info_inner = tk.Frame(info_card, bg=COLORS['bg_card'])
        info_inner.pack(fill="x", padx=25, pady=20)

        tk.Label(
            info_inner,
            text="📝 Personal Information",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Form fields in grid
        form_frame = tk.Frame(info_inner, bg=COLORS['bg_card'])
        form_frame.pack(fill="x")

        self.profile_entries = {}

        # Row 1: First name, Last name
        row1 = tk.Frame(form_frame, bg=COLORS['bg_card'])
        row1.pack(fill="x", pady=(0, 12))

        self._create_profile_field(row1, "First Name", "fname", side="left")
        self._create_profile_field(row1, "Last Name", "lname", side="left", padx=(20, 0))

        # Row 2: Email, Phone
        row2 = tk.Frame(form_frame, bg=COLORS['bg_card'])
        row2.pack(fill="x", pady=(0, 12))

        self._create_profile_field(row2, "Email", "email", side="left")
        self._create_profile_field(row2, "Phone", "phone", side="left", padx=(20, 0))

        # Row 3: Address (full width)
        row3 = tk.Frame(form_frame, bg=COLORS['bg_card'])
        row3.pack(fill="x")

        self._create_profile_field(row3, "Address", "address", side="left", width=40)

        # ===== PASSWORD SECTION =====
        password_card = tk.Frame(
            scrollable_frame,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border']
        )
        password_card.pack(fill="x", pady=(0, 15))

        password_inner = tk.Frame(password_card, bg=COLORS['bg_card'])
        password_inner.pack(fill="x", padx=25, pady=20)

        tk.Label(
            password_inner,
            text="🔐 Change Password",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            password_inner,
            text="Current password is required to save any changes",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        ).pack(anchor="w", pady=(0, 15))

        # Password fields
        pw_form = tk.Frame(password_inner, bg=COLORS['bg_card'])
        pw_form.pack(fill="x")

        pw_row1 = tk.Frame(pw_form, bg=COLORS['bg_card'])
        pw_row1.pack(fill="x", pady=(0, 12))

        self._create_profile_field(pw_row1, "Current Password *", "old_password", side="left", is_password=True)
        self._create_profile_field(pw_row1, "New Password", "new_password", side="left", padx=(20, 0), is_password=True)

        pw_row2 = tk.Frame(pw_form, bg=COLORS['bg_card'])
        pw_row2.pack(fill="x")

        self._create_profile_field(pw_row2, "Confirm New Password", "confirm_password", side="left", is_password=True)

        # Store references
        self.old_password_entry = self.profile_entries['old_password']
        self.new_password_entry = self.profile_entries['new_password']
        self.confirm_password_entry = self.profile_entries['confirm_password']

        # ===== ACTION BUTTONS =====
        btn_frame = tk.Frame(scrollable_frame, bg=COLORS['bg_dark'])
        btn_frame.pack(fill="x", pady=(10, 20))

        HoverButton(
            btn_frame,
            text="💾 Save Changes",
            command=self.save_profile,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            font=FONTS['button_large'],
            padx=25,
            pady=12
        ).pack(side="left", padx=(0, 10))

        HoverButton(
            btn_frame,
            text="🔄 Reset",
            command=self.load_profile_data,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            font=FONTS['button'],
            padx=20,
            pady=12
        ).pack(side="left")

    def _create_profile_field(self, parent, label, field_name, side="left", padx=(0, 0), width=20, is_password=False):
        """Helper to create profile form field."""
        frame = tk.Frame(parent, bg=COLORS['bg_card'])
        frame.pack(side=side, padx=padx)

        tk.Label(
            frame,
            text=label,
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        entry = ModernEntry(frame, width=width, show="●" if is_password else "")
        entry.pack(ipady=6)
        self.profile_entries[field_name] = entry

    def load_profile_data(self):
        """Load current user data into profile form."""
        user = Session.current_user
        if not user:
            return

        mapping = {
            'fname': user.get('FName', ''),
            'lname': user.get('LName', ''),
            'email': user.get('Email', ''),
            'phone': user.get('Phone', ''),
            'address': user.get('Address', ''),
        }

        for field, value in mapping.items():
            entry = self.profile_entries.get(field)
            if entry:
                entry.delete(0, tk.END)
                entry.insert(0, value or '')

        # Clear password fields
        self.old_password_entry.delete(0, tk.END)
        self.new_password_entry.delete(0, tk.END)
        self.confirm_password_entry.delete(0, tk.END)

    def save_profile(self):
        """Save profile changes with password verification."""
        old_password = self.old_password_entry.get()

        if not old_password:
            self._show_error_message("Current password is required to save changes")
            return

        is_valid = verify_password(Session.get_user_id(), old_password)

        if not is_valid:
            self._show_error_message("Current password is incorrect")
            return

        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if new_password or confirm_password:
            if new_password != confirm_password:
                self._show_error_message("New passwords do not match")
                return
            if len(new_password) < 4:
                self._show_error_message("New password must be at least 4 characters")
                return
            password_to_save = new_password
        else:
            password_to_save = old_password

        data = {
            'fname': self.profile_entries['fname'].get().strip(),
            'lname': self.profile_entries['lname'].get().strip(),
            'email': self.profile_entries['email'].get().strip(),
            'phone': self.profile_entries['phone'].get().strip(),
            'address': self.profile_entries['address'].get().strip(),
            'password': password_to_save
        }

        if not all([data['fname'], data['lname'], data['email']]):
            self._show_error_message("First name, last name, and email are required")
            return

        success, message = update_profile(Session.get_user_id(), Session.user_role, data)

        if success:
            Session.current_user['FName'] = data['fname']
            Session.current_user['LName'] = data['lname']
            Session.current_user['Email'] = data['email']
            Session.current_user['Phone'] = data['phone']
            Session.current_user['Address'] = data['address']

            self._show_success_message("Profile updated successfully!")

            self.old_password_entry.delete(0, tk.END)
            self.new_password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)
        else:
            self._show_error_message(message)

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
