# gui/customer_dashboard.py

import tkinter as tk
from tkinter import ttk, messagebox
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
from styles import COLORS, FONTS, HoverButton, ModernEntry, CardFrame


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

        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        # Create tabs
        self.create_browse_tab()
        self.create_cart_tab()
        self.create_orders_tab()
        self.create_profile_tab()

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
        """Create header with user info and logout."""
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=50)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)

        header_inner = tk.Frame(header, bg=COLORS['bg_medium'])
        header_inner.pack(fill="both", expand=True, padx=15, pady=8)

        # Logo and title
        tk.Label(
            header_inner,
            text="📚 BOOKSTORE",
            font=('Segoe UI', 14, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Right side - user info and logout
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
            command=self.handle_logout,
            bg=COLORS['accent_danger'],
            hover_bg='#ff6b81',
            padx=12,
            pady=4,
            font=('Segoe UI', 9, 'bold')
        ).pack(side="right")

    def handle_logout(self):
        """Handle logout with cart clearing."""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?\nYour cart will be cleared."):
            CustomerService.clear_cart_on_logout(Session.get_user_id())
            Session.logout()
            self.app.show_login()

    # ==================== BROWSE TAB ====================

    def create_browse_tab(self):
        """Create book browsing tab."""
        browse_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(browse_frame, text="  🔍 Browse  ")

        # Configure grid
        browse_frame.grid_rowconfigure(1, weight=1)
        browse_frame.grid_columnconfigure(0, weight=1)

        # ===== SEARCH SECTION =====
        search_card = CardFrame(browse_frame)
        search_card.grid(row=0, column=0, sticky="ew", padx=5, pady=5)

        # Search row
        search_row = tk.Frame(search_card, bg=COLORS['bg_card'])
        search_row.pack(fill="x", pady=(0, 8))

        tk.Label(search_row, text="🔍", font=('Segoe UI', 12),
                 bg=COLORS['bg_card'], fg=COLORS['accent_primary']).pack(side="left")

        self.search_entry = ModernEntry(search_row, width=25)
        self.search_entry.pack(side="left", padx=(10, 5), ipady=4)
        self.search_entry.bind("<Return>", lambda e: self.perform_search())

        HoverButton(search_row, text="SEARCH", command=self.perform_search,
                    padx=10, pady=4).pack(side="left", padx=2)

        HoverButton(search_row, text="ALL BOOKS", command=self.show_all_books,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=10, pady=4).pack(side="left", padx=2)

        # Filter row
        filter_row = tk.Frame(search_card, bg=COLORS['bg_card'])
        filter_row.pack(fill="x")

        tk.Label(filter_row, text="Category:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left")

        self.category_filter_var = tk.StringVar(value="All")
        categories = ["All"] + get_all_categories()
        category_combo = ttk.Combobox(filter_row, textvariable=self.category_filter_var,
                                      values=categories, state="readonly", width=10)
        category_combo.pack(side="left", padx=5)
        category_combo.bind("<<ComboboxSelected>>", lambda e: self.perform_search())

        tk.Label(filter_row, text="Publisher:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left", padx=(15, 0))

        self.publisher_filter_entry = ModernEntry(filter_row, width=15)
        self.publisher_filter_entry.pack(side="left", padx=5, ipady=3)

        HoverButton(filter_row, text="FILTER", command=self.filter_by_publisher,
                    bg=COLORS['accent_secondary'], hover_bg='#0fb9aa',
                    padx=8, pady=3).pack(side="left", padx=5)

        # Add to cart controls (on the right)
        cart_controls = tk.Frame(filter_row, bg=COLORS['bg_card'])
        cart_controls.pack(side="right")

        tk.Label(cart_controls, text="Qty:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left")

        self.quantity_var = tk.StringVar(value="1")
        quantity_spin = ttk.Spinbox(cart_controls, from_=1, to=99, width=4,
                                    textvariable=self.quantity_var)
        quantity_spin.pack(side="left", padx=5)

        HoverButton(cart_controls, text="🛒 ADD", command=self.add_selected_to_cart,
                    bg=COLORS['accent_success'], hover_bg='#00e676',
                    padx=10, pady=3).pack(side="left", padx=(5, 0))

        HoverButton(cart_controls, text="📖 DETAILS", command=self.view_book_details,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=8, pady=3).pack(side="left", padx=(5, 0))

        # ===== RESULTS TREEVIEW =====
        tree_container = tk.Frame(browse_frame, bg=COLORS['border'])
        tree_container.grid(row=1, column=0, sticky="nsew", padx=5, pady=(0, 5))

        columns = ("ISBN", "Title", "Author", "Category", "Year", "Publisher", "Price")
        self.books_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        self.books_tree.heading("ISBN", text="ISBN")
        self.books_tree.heading("Title", text="Title")
        self.books_tree.heading("Author", text="Author")
        self.books_tree.heading("Category", text="Category")
        self.books_tree.heading("Year", text="Year")
        self.books_tree.heading("Publisher", text="Publisher")
        self.books_tree.heading("Price", text="Price")

        self.books_tree.column("ISBN", width=100)
        self.books_tree.column("Title", width=180)
        self.books_tree.column("Author", width=120)
        self.books_tree.column("Category", width=70)
        self.books_tree.column("Year", width=50)
        self.books_tree.column("Publisher", width=100)
        self.books_tree.column("Price", width=60)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=scrollbar.set)

        self.books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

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
            messagebox.showinfo("Search", "No books found matching your criteria")

    def filter_by_publisher(self):
        """Filter books by publisher name."""
        publisher = self.publisher_filter_entry.get().strip()
        if not publisher:
            messagebox.showwarning("Warning", "Please enter a publisher name")
            return

        books = search_books_by_publisher(publisher)
        self.display_books(books)

        if not books:
            messagebox.showinfo("Search", f"No books found from publisher '{publisher}'")

    def display_books(self, books):
        """Display books in treeview."""
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)

        for book in books:
            self.books_tree.insert("", "end", values=(
                book['ISBN'],
                book['Title'],
                book.get('Authors', 'Unknown'),
                book['Category'],
                book.get('PublicationYear', 'N/A'),
                book.get('PublisherName', 'Unknown'),
                f"${book['Price']:.2f}"
            ))

    def add_selected_to_cart(self):
        """Add selected book to cart."""
        selected = self.books_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book first")
            return

        item = self.books_tree.item(selected[0])
        isbn = item['values'][0]
        title = item['values'][1]

        try:
            quantity = int(self.quantity_var.get())
            if quantity <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid quantity")
            return

        success, message = CustomerService.add_to_cart(Session.get_user_id(), isbn, quantity)

        if success:
            messagebox.showinfo("Success", f"Added {quantity}x '{title}' to cart")
            self.quantity_var.set("1")
        else:
            messagebox.showerror("Error", message)

    def view_book_details(self):
        """Show book details in popup."""
        selected = self.books_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book first")
            return

        item = self.books_tree.item(selected[0])
        isbn = item['values'][0]

        book = get_book_details(isbn)
        if book:
            details = f"""📖 {book['Title']}

ISBN: {book['ISBN']}
Author(s): {book.get('AuthorNames', 'Unknown')}
Publisher: {book['PublisherName']}
Year: {book['PublicationYear']}
Category: {book['Category']}

💰 Price: ${book['Price']:.2f}
📦 In Stock: {book['StockQuantity']}"""
            messagebox.showinfo("Book Details", details)
        else:
            messagebox.showerror("Error", "Could not load book details")

    # ==================== CART TAB ====================

    def create_cart_tab(self):
        """Create shopping cart tab."""
        cart_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(cart_frame, text="  🛒 Cart  ")

        # Configure grid
        cart_frame.grid_rowconfigure(0, weight=1)
        cart_frame.grid_columnconfigure(0, weight=1)

        # ===== CART ITEMS =====
        top_frame = tk.Frame(cart_frame, bg=COLORS['bg_dark'])
        top_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        top_frame.grid_rowconfigure(1, weight=1)
        top_frame.grid_columnconfigure(0, weight=1)

        # Header with buttons
        header_row = tk.Frame(top_frame, bg=COLORS['bg_dark'])
        header_row.grid(row=0, column=0, sticky="ew", pady=(0, 5))

        tk.Label(header_row, text="🛒 Your Cart", font=('Segoe UI', 11, 'bold'),
                 bg=COLORS['bg_dark'], fg=COLORS['text_primary']).pack(side="left")

        # Cart action buttons
        HoverButton(header_row, text="🗑️ CLEAR", command=self.clear_entire_cart,
                    bg=COLORS['accent_warning'], hover_bg='#ffca28',
                    fg=COLORS['text_dark'], padx=8, pady=3).pack(side="right", padx=(5, 0))

        HoverButton(header_row, text="❌ REMOVE", command=self.remove_selected_from_cart,
                    bg=COLORS['accent_danger'], hover_bg='#ff6b81',
                    padx=8, pady=3).pack(side="right", padx=(5, 0))

        HoverButton(header_row, text="🔄 REFRESH", command=self.refresh_cart,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=8, pady=3).pack(side="right")

        # Total display
        self.total_label = tk.Label(header_row, text="Total: $0.00",
                                    font=('Segoe UI', 12, 'bold'),
                                    bg=COLORS['bg_dark'], fg=COLORS['accent_primary'])
        self.total_label.pack(side="right", padx=20)

        # Treeview
        tree_container = tk.Frame(top_frame, bg=COLORS['border'])
        tree_container.grid(row=1, column=0, sticky="nsew")

        columns = ("ISBN", "Title", "Price", "Qty", "Subtotal")
        self.cart_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        self.cart_tree.heading("ISBN", text="ISBN")
        self.cart_tree.heading("Title", text="Title")
        self.cart_tree.heading("Price", text="Price")
        self.cart_tree.heading("Qty", text="Qty")
        self.cart_tree.heading("Subtotal", text="Subtotal")

        self.cart_tree.column("ISBN", width=110)
        self.cart_tree.column("Title", width=250)
        self.cart_tree.column("Price", width=80)
        self.cart_tree.column("Qty", width=50)
        self.cart_tree.column("Subtotal", width=90)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=scrollbar.set)

        self.cart_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ===== CHECKOUT SECTION =====
        checkout_card = CardFrame(cart_frame)
        checkout_card.grid(row=1, column=0, sticky="ew", padx=5, pady=(0, 5))

        checkout_row = tk.Frame(checkout_card, bg=COLORS['bg_card'])
        checkout_row.pack(fill="x")

        tk.Label(checkout_row, text="💳 Payment:", font=('Segoe UI', 10, 'bold'),
                 bg=COLORS['bg_card'], fg=COLORS['accent_primary']).pack(side="left")

        tk.Label(checkout_row, text="Card:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left", padx=(15, 5))

        self.card_number_entry = ModernEntry(checkout_row, width=16)
        self.card_number_entry.pack(side="left", ipady=3)

        tk.Label(checkout_row, text="Expiry:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left", padx=(10, 5))

        self.expiry_entry = ModernEntry(checkout_row, width=6)
        self.expiry_entry.pack(side="left", ipady=3)

        tk.Label(checkout_row, text="CVV:", font=('Segoe UI', 9),
                 bg=COLORS['bg_card'], fg=COLORS['text_secondary']).pack(side="left", padx=(10, 5))

        self.cvv_entry = ModernEntry(checkout_row, width=4, show="•")
        self.cvv_entry.pack(side="left", ipady=3)

        HoverButton(checkout_row, text="💳 CHECKOUT", command=self.checkout,
                    bg=COLORS['accent_success'], hover_bg='#00e676',
                    padx=20, pady=6, font=('Segoe UI', 10, 'bold')).pack(side="right")

    def refresh_cart(self):
        """Refresh cart display."""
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

        self.total_label.config(text=f"Total: ${total:.2f}")

    def remove_selected_from_cart(self):
        """Remove selected item from cart."""
        selected = self.cart_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an item to remove")
            return

        item = self.cart_tree.item(selected[0])
        isbn = item['values'][0]
        title = item['values'][1]

        if messagebox.askyesno("Confirm", f"Remove '{title}' from cart?"):
            success, message = CustomerService.remove_from_cart(Session.get_user_id(), isbn)
            if success:
                self.refresh_cart()
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)

    def clear_entire_cart(self):
        """Clear all items from cart."""
        if messagebox.askyesno("Confirm", "Remove ALL items from your cart?"):
            success, message = CustomerService.clear_cart_on_logout(Session.get_user_id())
            if success:
                self.refresh_cart()
                messagebox.showinfo("Success", "Cart cleared")
            else:
                messagebox.showerror("Error", message)

    def checkout(self):
        """Process checkout."""
        card_number = self.card_number_entry.get().strip()
        expiry = self.expiry_entry.get().strip()
        cvv = self.cvv_entry.get().strip()

        if not all([card_number, expiry, cvv]):
            messagebox.showerror("Error", "Please fill in all payment details")
            return

        if not card_number.isdigit() or len(card_number) != 16:
            messagebox.showerror("Error", "Card number must be 16 digits")
            return

        cart_items = CustomerService.get_cart(Session.get_user_id())
        if not cart_items:
            messagebox.showerror("Error", "Your cart is empty")
            return

        if messagebox.askyesno("Confirm Purchase", "Complete this purchase?"):
            success, order_id, message = CustomerService.checkout(
                Session.get_user_id(), card_number, expiry, cvv
            )

            if success:
                messagebox.showinfo("Success", f"🎉 Order placed!\nOrder ID: {order_id}")
                self.card_number_entry.delete(0, tk.END)
                self.expiry_entry.delete(0, tk.END)
                self.cvv_entry.delete(0, tk.END)
                self.refresh_cart()
            else:
                messagebox.showerror("Checkout Failed", message)

    # ==================== ORDERS TAB ====================

    def create_orders_tab(self):
        """Create order history tab."""
        orders_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(orders_frame, text="  📋 Orders  ")

        orders_frame.grid_rowconfigure(1, weight=1)
        orders_frame.grid_columnconfigure(0, weight=1)

        # Header
        header_row = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        header_row.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))

        tk.Label(header_row, text="📋 Order History", font=('Segoe UI', 11, 'bold'),
                 bg=COLORS['bg_dark'], fg=COLORS['text_primary']).pack(side="left")

        HoverButton(header_row, text="🔄 REFRESH", command=self.refresh_order_history,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=10, pady=4).pack(side="right")

        # Treeview
        tree_container = tk.Frame(orders_frame, bg=COLORS['border'])
        tree_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        columns = ("OrderID", "Date", "ISBN", "Title", "Qty", "Price", "Total")
        self.orders_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        self.orders_tree.heading("OrderID", text="Order #")
        self.orders_tree.heading("Date", text="Date")
        self.orders_tree.heading("ISBN", text="ISBN")
        self.orders_tree.heading("Title", text="Book Title")
        self.orders_tree.heading("Qty", text="Qty")
        self.orders_tree.heading("Price", text="Price")
        self.orders_tree.heading("Total", text="Order Total")

        self.orders_tree.column("OrderID", width=60)
        self.orders_tree.column("Date", width=90)
        self.orders_tree.column("ISBN", width=100)
        self.orders_tree.column("Title", width=180)
        self.orders_tree.column("Qty", width=40)
        self.orders_tree.column("Price", width=70)
        self.orders_tree.column("Total", width=80)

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
                order['OrderID'],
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

        # Profile card
        profile_card = CardFrame(profile_frame)
        profile_card.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Configure inner grid
        profile_card.grid_columnconfigure(1, weight=1)
        profile_card.grid_columnconfigure(3, weight=1)

        tk.Label(
            profile_card, text="👤 Edit Profile", font=('Segoe UI', 12, 'bold'),
            bg=COLORS['bg_card'], fg=COLORS['accent_primary']
        ).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        self.profile_entries = {}

        # Left column fields
        left_fields = [
            ("First Name:", "fname", 1),
            ("Last Name:", "lname", 2),
            ("Email:", "email", 3),
        ]

        # Right column fields
        right_fields = [
            ("Phone:", "phone", 1),
            ("Address:", "address", 2),
        ]

        for label, field, row in left_fields:
            tk.Label(profile_card, text=label, font=('Segoe UI', 9),
                     bg=COLORS['bg_card'], fg=COLORS['text_secondary']
                     ).grid(row=row, column=0, sticky="e", padx=(0, 5), pady=4)
            entry = ModernEntry(profile_card, width=25)
            entry.grid(row=row, column=1, sticky="w", padx=(0, 20), pady=4, ipady=3)
            self.profile_entries[field] = entry

        for label, field, row in right_fields:
            tk.Label(profile_card, text=label, font=('Segoe UI', 9),
                     bg=COLORS['bg_card'], fg=COLORS['text_secondary']
                     ).grid(row=row, column=2, sticky="e", padx=(0, 5), pady=4)
            entry = ModernEntry(profile_card, width=25)
            entry.grid(row=row, column=3, sticky="w", pady=4, ipady=3)
            self.profile_entries[field] = entry

        # Password section separator
        tk.Frame(profile_card, bg=COLORS['border'], height=1
                 ).grid(row=4, column=0, columnspan=4, sticky="ew", pady=15)

        tk.Label(profile_card, text="🔐 Change Password", font=('Segoe UI', 10, 'bold'),
                 bg=COLORS['bg_card'], fg=COLORS['accent_primary']
                 ).grid(row=5, column=0, columnspan=4, sticky="w", pady=(0, 10))

        # Password fields
        password_fields = [
            ("Current Password: *", "old_password", 6, 0),
            ("New Password:", "new_password", 6, 2),
            ("Confirm New:", "confirm_password", 7, 0),
        ]

        for label, field, row, col in password_fields:
            tk.Label(profile_card, text=label, font=('Segoe UI', 9),
                     bg=COLORS['bg_card'], fg=COLORS['text_secondary']
                     ).grid(row=row, column=col, sticky="e", padx=(0, 5), pady=4)
            entry = ModernEntry(profile_card, width=20, show="•")
            entry.grid(row=row, column=col+1, sticky="w", padx=(0, 20), pady=4, ipady=3)
            self.profile_entries[field] = entry

        # Store references for password entries
        self.old_password_entry = self.profile_entries['old_password']
        self.new_password_entry = self.profile_entries['new_password']
        self.confirm_password_entry = self.profile_entries['confirm_password']

        # Hints
        tk.Label(profile_card, text="* Current password required to save | Leave new password blank to keep current",
                 font=('Segoe UI', 8), bg=COLORS['bg_card'], fg=COLORS['text_muted']
                 ).grid(row=8, column=0, columnspan=4, sticky="w", pady=(5, 0))

        # Buttons
        btn_frame = tk.Frame(profile_card, bg=COLORS['bg_card'])
        btn_frame.grid(row=9, column=0, columnspan=4, pady=(20, 0))

        HoverButton(btn_frame, text="💾 SAVE CHANGES", command=self.save_profile,
                    bg=COLORS['accent_success'], hover_bg='#00e676',
                    padx=20, pady=8).pack(side="left", padx=5)

        HoverButton(btn_frame, text="🔄 RESET", command=self.load_profile_data,
                    bg=COLORS['bg_light'], hover_bg=COLORS['border_light'],
                    padx=15, pady=8).pack(side="left", padx=5)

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
            messagebox.showerror("Error", "Current password is required to save changes")
            return

        is_valid = verify_password(Session.get_user_id(), old_password)

        if not is_valid:
            messagebox.showerror("Error", "Current password is incorrect")
            return

        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if new_password or confirm_password:
            if new_password != confirm_password:
                messagebox.showerror("Error", "New passwords do not match")
                return
            if len(new_password) < 4:
                messagebox.showerror("Error", "New password must be at least 4 characters")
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
            messagebox.showerror("Error", "First name, last name, and email are required")
            return

        success, message = update_profile(Session.get_user_id(), Session.user_role, data)

        if success:
            Session.current_user['FName'] = data['fname']
            Session.current_user['LName'] = data['lname']
            Session.current_user['Email'] = data['email']
            Session.current_user['Phone'] = data['phone']
            Session.current_user['Address'] = data['address']

            messagebox.showinfo("Success", "✅ Profile updated!")

            self.old_password_entry.delete(0, tk.END)
            self.new_password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", message)