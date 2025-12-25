# gui/customer_dashboard.py

import tkinter as tk
from tkinter import ttk, messagebox
from session import Session
from services.customer_service import CustomerService
from services.shared_service import search_books, get_book_details, get_all_categories
from styles import COLORS, FONTS, HoverButton, ModernEntry, CardFrame, create_styled_text


class CustomerDashboard(tk.Frame):
    """Customer dashboard with modern dark theme."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg_dark'])
        self.app = app

        # Create header
        self.create_header()

        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Create tabs
        self.create_browse_tab()
        self.create_cart_tab()

        # Bind tab change event
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

    def on_tab_changed(self, event):
        """Refresh data when tab changes."""
        selected_tab = self.notebook.index(self.notebook.select())
        if selected_tab == 1:  # Cart tab
            self.refresh_cart()

    def create_header(self):
        """Create header with user info and logout."""
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=60)
        header.pack(fill="x", padx=0, pady=0)
        header.pack_propagate(False)

        # Inner padding
        header_inner = tk.Frame(header, bg=COLORS['bg_medium'])
        header_inner.pack(fill="both", expand=True, padx=20, pady=10)

        # Logo and title
        title_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="📚",
            font=('Segoe UI', 20),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left", padx=(0, 10))

        tk.Label(
            title_frame,
            text="BOOKSTORE",
            font=('Segoe UI', 16, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Right side - user info and logout
        right_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        right_frame.pack(side="right")

        # User info
        user_frame = tk.Frame(right_frame, bg=COLORS['bg_medium'])
        user_frame.pack(side="left", padx=(0, 15))

        tk.Label(
            user_frame,
            text=f"👤 {Session.get_full_name()}",
            font=FONTS['body_bold'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Logout button
        logout_btn = HoverButton(
            right_frame,
            text="LOGOUT",
            command=self.app.logout,
            bg=COLORS['accent_danger'],
            hover_bg='#ff6b81',
            padx=15,
            pady=6,
            font=('Segoe UI', 9, 'bold')
        )
        logout_btn.pack(side="right")

    # ==================== BROWSE TAB ====================

    def create_browse_tab(self):
        """Create book browsing tab."""
        browse_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(browse_frame, text="  🔍 Browse Books  ")

        # Search section
        search_card = CardFrame(browse_frame)
        search_card.pack(fill="x", padx=10, pady=10)

        # Search title
        tk.Label(
            search_card,
            text="🔍 Search Books",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Search row
        search_row = tk.Frame(search_card, bg=COLORS['bg_card'])
        search_row.pack(fill="x")

        tk.Label(
            search_row,
            text="Search by ISBN, Title, or Author:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(0, 10))

        self.search_entry = ModernEntry(search_row, width=40)
        self.search_entry.pack(side="left", padx=5, ipady=6)
        self.search_entry.bind("<Return>", lambda e: self.perform_search())

        HoverButton(
            search_row,
            text="SEARCH",
            command=self.perform_search,
            padx=20,
            pady=8
        ).pack(side="left", padx=10)

        HoverButton(
            search_row,
            text="CLEAR",
            command=self.clear_search,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            padx=15,
            pady=8
        ).pack(side="left")

        # Results section
        results_frame = tk.Frame(browse_frame, bg=COLORS['bg_dark'])
        results_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # Results label
        tk.Label(
            results_frame,
            text="📖 Search Results",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(anchor="w", pady=(0, 10))

        # Treeview container
        tree_container = tk.Frame(results_frame, bg=COLORS['border'])
        tree_container.pack(fill="both", expand=True)

        # Treeview for books
        columns = ("ISBN", "Title", "Author", "Category", "Price", "Stock")
        self.books_tree = ttk.Treeview(tree_container, columns=columns, show="headings", height=12)

        # Configure columns
        self.books_tree.heading("ISBN", text="ISBN")
        self.books_tree.heading("Title", text="Title")
        self.books_tree.heading("Author", text="Author")
        self.books_tree.heading("Category", text="Category")
        self.books_tree.heading("Price", text="Price")
        self.books_tree.heading("Stock", text="Stock")

        self.books_tree.column("ISBN", width=130)
        self.books_tree.column("Title", width=220)
        self.books_tree.column("Author", width=150)
        self.books_tree.column("Category", width=90)
        self.books_tree.column("Price", width=80)
        self.books_tree.column("Stock", width=60)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.books_tree.yview)
        self.books_tree.configure(yscrollcommand=scrollbar.set)

        self.books_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Add to cart section
        cart_card = CardFrame(browse_frame)
        cart_card.pack(fill="x", padx=10, pady=(0, 10))

        cart_row = tk.Frame(cart_card, bg=COLORS['bg_card'])
        cart_row.pack(fill="x")

        tk.Label(
            cart_row,
            text="Quantity:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(0, 10))

        self.quantity_var = tk.StringVar(value="1")
        quantity_spin = ttk.Spinbox(cart_row, from_=1, to=99, width=8,
                                    textvariable=self.quantity_var, font=FONTS['input'])
        quantity_spin.pack(side="left", padx=5)

        HoverButton(
            cart_row,
            text="🛒 ADD TO CART",
            command=self.add_selected_to_cart,
            bg=COLORS['accent_success'],
            hover_bg='#00e676',
            padx=20,
            pady=8
        ).pack(side="left", padx=15)

        HoverButton(
            cart_row,
            text="📖 VIEW DETAILS",
            command=self.view_book_details,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            padx=15,
            pady=8
        ).pack(side="left")

    def perform_search(self):
        """Search books by term."""
        term = self.search_entry.get().strip()
        if not term:
            messagebox.showwarning("Warning", "Please enter a search term")
            return

        books = search_books(term)
        self.display_books(books)

        if not books:
            messagebox.showinfo("Search", f"No books found matching '{term}'")

    def clear_search(self):
        """Clear search results."""
        self.search_entry.delete(0, tk.END)
        for item in self.books_tree.get_children():
            self.books_tree.delete(item)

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
                f"${book['Price']:.2f}",
                book['StockQuantity']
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
            details = f"""
📖 {book['Title']}

ISBN: {book['ISBN']}
Author(s): {book.get('AuthorNames', 'Unknown')}
Publisher: {book['PublisherName']}
Year: {book['PublicationYear']}
Category: {book['Category']}

💰 Price: ${book['Price']:.2f}
📦 In Stock: {book['StockQuantity']}
            """
            messagebox.showinfo("Book Details", details.strip())
        else:
            messagebox.showerror("Error", "Could not load book details")

    # ==================== CART TAB ====================

    def create_cart_tab(self):
        """Create shopping cart tab."""
        cart_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(cart_frame, text="  🛒 Shopping Cart  ")

        # Cart items section
        items_label = tk.Label(
            cart_frame,
            text="🛒 Your Cart",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        items_label.pack(anchor="w", padx=10, pady=(15, 10))

        # Treeview container
        tree_container = tk.Frame(cart_frame, bg=COLORS['border'])
        tree_container.pack(fill="both", expand=True, padx=10)

        # Treeview for cart
        columns = ("ISBN", "Title", "Price", "Quantity", "Subtotal")
        self.cart_tree = ttk.Treeview(tree_container, columns=columns, show="headings", height=10)

        self.cart_tree.heading("ISBN", text="ISBN")
        self.cart_tree.heading("Title", text="Title")
        self.cart_tree.heading("Price", text="Price")
        self.cart_tree.heading("Quantity", text="Qty")
        self.cart_tree.heading("Subtotal", text="Subtotal")

        self.cart_tree.column("ISBN", width=130)
        self.cart_tree.column("Title", width=280)
        self.cart_tree.column("Price", width=90)
        self.cart_tree.column("Quantity", width=60)
        self.cart_tree.column("Subtotal", width=100)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=scrollbar.set)

        self.cart_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Refresh button and total
        summary_frame = tk.Frame(cart_frame, bg=COLORS['bg_dark'])
        summary_frame.pack(fill="x", padx=10, pady=15)

        HoverButton(
            summary_frame,
            text="🔄 REFRESH CART",
            command=self.refresh_cart,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            padx=15,
            pady=8
        ).pack(side="left")

        self.total_label = tk.Label(
            summary_frame,
            text="Total: $0.00",
            font=('Segoe UI', 18, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['accent_primary']
        )
        self.total_label.pack(side="right")

        # Checkout section
        checkout_card = CardFrame(cart_frame)
        checkout_card.pack(fill="x", padx=10, pady=(0, 15))

        tk.Label(
            checkout_card,
            text="💳 Payment Details",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Card fields row
        card_row = tk.Frame(checkout_card, bg=COLORS['bg_card'])
        card_row.pack(fill="x")

        # Card number
        tk.Label(
            card_row,
            text="Card Number:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(0, 5))

        self.card_number_entry = ModernEntry(card_row, width=20)
        self.card_number_entry.pack(side="left", padx=5, ipady=6)

        # Expiry
        tk.Label(
            card_row,
            text="Expiry:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(15, 5))

        self.expiry_entry = ModernEntry(card_row, width=8)
        self.expiry_entry.pack(side="left", padx=5, ipady=6)

        # CVV
        tk.Label(
            card_row,
            text="CVV:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(15, 5))

        self.cvv_entry = ModernEntry(card_row, width=6, show="•")
        self.cvv_entry.pack(side="left", padx=5, ipady=6)

        # Checkout button
        HoverButton(
            checkout_card,
            text="💳 COMPLETE PURCHASE",
            command=self.checkout,
            bg=COLORS['accent_success'],
            hover_bg='#00e676',
            padx=30,
            pady=12,
            font=('Segoe UI', 11, 'bold')
        ).pack(pady=(20, 0))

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
                messagebox.showinfo("Success", f"🎉 Order placed successfully!\nOrder ID: {order_id}")
                self.card_number_entry.delete(0, tk.END)
                self.expiry_entry.delete(0, tk.END)
                self.cvv_entry.delete(0, tk.END)
                self.refresh_cart()
            else:
                messagebox.showerror("Checkout Failed", message)