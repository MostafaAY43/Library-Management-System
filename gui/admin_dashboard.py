# gui/admin_dashboard.py

import tkinter as tk
from tkinter import ttk, messagebox
from session import Session
from services.admin_service import AdminService
from services.shared_service import search_books, get_book_details, get_all_categories
from queries.report_queries import ReportQueries
from styles import COLORS, FONTS, HoverButton, ModernEntry, CardFrame, create_styled_text
from datetime import datetime


class AdminDashboard(tk.Frame):
    """Admin dashboard with modern dark theme."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg_dark'])
        self.app = app

        # Create header
        self.create_header()

        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=(0, 15))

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
        header = tk.Frame(self, bg=COLORS['bg_medium'], height=60)
        header.pack(fill="x")
        header.pack_propagate(False)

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
            text="ADMIN DASHBOARD",
            font=('Segoe UI', 16, 'bold'),
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        # Admin badge
        tk.Label(
            title_frame,
            text="  ADMIN",
            font=('Segoe UI', 9, 'bold'),
            bg=COLORS['accent_primary'],
            fg=COLORS['text_primary'],
            padx=8,
            pady=2
        ).pack(side="left", padx=15)

        # Right side
        right_frame = tk.Frame(header_inner, bg=COLORS['bg_medium'])
        right_frame.pack(side="right")

        tk.Label(
            right_frame,
            text=f"👤 {Session.get_full_name()}",
            font=FONTS['body_bold'],
            bg=COLORS['bg_medium'],
            fg=COLORS['text_primary']
        ).pack(side="left", padx=(0, 15))

        HoverButton(
            right_frame,
            text="LOGOUT",
            command=self.app.logout,
            bg=COLORS['accent_danger'],
            hover_bg='#ff6b81',
            padx=15,
            pady=6,
            font=('Segoe UI', 9, 'bold')
        ).pack(side="right")

    # ==================== BOOKS TAB ====================

    def create_books_tab(self):
        """Create books management tab."""
        books_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(books_frame, text="  📖 Books  ")

        # Two columns layout
        columns_frame = tk.Frame(books_frame, bg=COLORS['bg_dark'])
        columns_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Left column - Add Book
        left_col = tk.Frame(columns_frame, bg=COLORS['bg_dark'])
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 5))

        # Add Book Card
        add_card = CardFrame(left_col)
        add_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            add_card,
            text="➕ Add New Book",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Book form fields
        self.book_entries = {}

        fields = [
            ("ISBN:", "isbn"),
            ("Title:", "title"),
            ("Year:", "year"),
            ("Price:", "price"),
            ("Stock:", "stock"),
            ("Threshold:", "threshold"),
            ("Publisher ID:", "publisher_id"),
            ("Author IDs:", "author_ids"),
        ]

        for label, field in fields:
            row = tk.Frame(add_card, bg=COLORS['bg_card'])
            row.pack(fill="x", pady=3)

            tk.Label(
                row,
                text=label,
                font=FONTS['body'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary'],
                width=12,
                anchor="e"
            ).pack(side="left")

            entry = ModernEntry(row, width=20)
            entry.pack(side="left", padx=5, ipady=4)
            self.book_entries[field] = entry

        # Category dropdown
        cat_row = tk.Frame(add_card, bg=COLORS['bg_card'])
        cat_row.pack(fill="x", pady=3)

        tk.Label(
            cat_row,
            text="Category:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary'],
            width=12,
            anchor="e"
        ).pack(side="left")

        self.category_var = tk.StringVar()
        categories = get_all_categories()
        cat_combo = ttk.Combobox(cat_row, textvariable=self.category_var,
                                 values=categories, state="readonly", width=18)
        cat_combo.pack(side="left", padx=5)
        if categories:
            cat_combo.current(0)

        HoverButton(
            add_card,
            text="➕ ADD BOOK",
            command=self.add_book,
            bg=COLORS['accent_success'],
            hover_bg='#00e676',
            padx=20,
            pady=10
        ).pack(pady=(15, 0))

        # Modify Stock Card
        modify_card = CardFrame(left_col)
        modify_card.pack(fill="x")

        tk.Label(
            modify_card,
            text="📝 Modify Book Stock",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # ISBN row
        isbn_row = tk.Frame(modify_card, bg=COLORS['bg_card'])
        isbn_row.pack(fill="x", pady=5)

        tk.Label(
            isbn_row,
            text="ISBN:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary'],
            width=12,
            anchor="e"
        ).pack(side="left")

        self.modify_isbn_entry = ModernEntry(isbn_row, width=15)
        self.modify_isbn_entry.pack(side="left", padx=5, ipady=4)

        HoverButton(
            isbn_row,
            text="🔍 FIND",
            command=self.find_book_to_modify,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            padx=10,
            pady=4
        ).pack(side="left", padx=5)

        # Current stock display
        self.current_stock_label = tk.Label(
            modify_card,
            text="Current Stock: -",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        )
        self.current_stock_label.pack(pady=10)

        # New stock row
        stock_row = tk.Frame(modify_card, bg=COLORS['bg_card'])
        stock_row.pack(fill="x", pady=5)

        tk.Label(
            stock_row,
            text="New Stock:",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary'],
            width=12,
            anchor="e"
        ).pack(side="left")

        self.new_stock_entry = ModernEntry(stock_row, width=10)
        self.new_stock_entry.pack(side="left", padx=5, ipady=4)

        HoverButton(
            modify_card,
            text="💾 UPDATE STOCK",
            command=self.update_stock,
            padx=20,
            pady=10
        ).pack(pady=(15, 0))

        # Right column - Search
        right_col = tk.Frame(columns_frame, bg=COLORS['bg_dark'])
        right_col.pack(side="right", fill="both", expand=True, padx=(5, 0))

        # Search Card
        search_card = CardFrame(right_col)
        search_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            search_card,
            text="🔍 Search Books",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 10))

        search_row = tk.Frame(search_card, bg=COLORS['bg_card'])
        search_row.pack(fill="x")

        self.admin_search_entry = ModernEntry(search_row, width=25)
        self.admin_search_entry.pack(side="left", padx=(0, 10), ipady=6)
        self.admin_search_entry.bind("<Return>", lambda e: self.admin_search_books())

        HoverButton(
            search_row,
            text="🔍 SEARCH",
            command=self.admin_search_books,
            padx=15,
            pady=8
        ).pack(side="left", padx=(0, 5))

        HoverButton(
            search_row,
            text="⚠️ LOW STOCK",
            command=self.show_low_stock,
            bg=COLORS['accent_warning'],
            hover_bg='#ffca28',
            fg=COLORS['text_dark'],
            padx=15,
            pady=8
        ).pack(side="left")

        # Results treeview
        tree_frame = tk.Frame(right_col, bg=COLORS['border'])
        tree_frame.pack(fill="both", expand=True)

        columns = ("ISBN", "Title", "Stock", "Threshold")
        self.admin_books_tree = ttk.Treeview(tree_frame, columns=columns,
                                             show="headings", height=15)

        self.admin_books_tree.heading("ISBN", text="ISBN")
        self.admin_books_tree.heading("Title", text="Title")
        self.admin_books_tree.heading("Stock", text="Stock")
        self.admin_books_tree.heading("Threshold", text="Threshold")

        self.admin_books_tree.column("ISBN", width=130)
        self.admin_books_tree.column("Title", width=180)
        self.admin_books_tree.column("Stock", width=60)
        self.admin_books_tree.column("Threshold", width=80)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.admin_books_tree.yview)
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
            else:
                messagebox.showerror("Error", message)

        except ValueError as e:
            messagebox.showerror("Error", "Please enter valid numeric values")

    def find_book_to_modify(self):
        """Find book details for modification."""
        isbn = self.modify_isbn_entry.get().strip()
        if not isbn:
            messagebox.showwarning("Warning", "Please enter an ISBN")
            return

        book = get_book_details(isbn)
        if book:
            self.current_stock_label.config(
                text=f"📦 Stock: {book['StockQuantity']}  |  ⚠️ Threshold: {book['ThresholdQuantity']}",
                fg=COLORS['text_primary']
            )
            self.new_stock_entry.delete(0, tk.END)
            self.new_stock_entry.insert(0, str(book['StockQuantity']))
        else:
            self.current_stock_label.config(text="❌ Book not found", fg=COLORS['accent_danger'])

    def update_stock(self):
        """Update book stock."""
        isbn = self.modify_isbn_entry.get().strip()
        if not isbn:
            messagebox.showwarning("Warning", "Please enter an ISBN and find the book first")
            return

        try:
            new_stock = int(self.new_stock_entry.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid stock quantity")
            return

        success, message = AdminService.modify_book(isbn, {'StockQuantity': new_stock})

        if success:
            messagebox.showinfo("Success", "✅ " + message)
            self.find_book_to_modify()
        else:
            messagebox.showerror("Error", message)

    def admin_search_books(self):
        """Search books in admin panel."""
        term = self.admin_search_entry.get().strip()
        if not term:
            messagebox.showwarning("Warning", "Please enter a search term")
            return

        books = search_books(term)

        for item in self.admin_books_tree.get_children():
            self.admin_books_tree.delete(item)

        for book in books:
            tags = ()
            if book['StockQuantity'] < book['ThresholdQuantity']:
                tags = ('low_stock',)

            self.admin_books_tree.insert("", "end", values=(
                book['ISBN'],
                book['Title'],
                book['StockQuantity'],
                book['ThresholdQuantity']
            ), tags=tags)

        self.admin_books_tree.tag_configure('low_stock', background=COLORS['accent_danger'])

        if not books:
            messagebox.showinfo("Search", "No books found")

    def show_low_stock(self):
        """Show books below threshold."""
        low_stock = ReportQueries.get_low_stock_books()

        for item in self.admin_books_tree.get_children():
            self.admin_books_tree.delete(item)

        for book in low_stock:
            self.admin_books_tree.insert("", "end", values=(
                book['ISBN'],
                book['Title'],
                book['StockQuantity'],
                book['ThresholdQuantity']
            ), tags=('low_stock',))

        self.admin_books_tree.tag_configure('low_stock', background=COLORS['accent_danger'])

        if not low_stock:
            messagebox.showinfo("Low Stock", "✅ All books are well stocked!")

    # ==================== ORDERS TAB ====================

    def create_orders_tab(self):
        """Create orders tab."""
        orders_frame = tk.Frame(self.notebook, bg=COLORS['bg_dark'])
        self.notebook.add(orders_frame, text="  📦 Orders  ")

        # Header
        header_frame = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        header_frame.pack(fill="x", padx=10, pady=(15, 10))

        tk.Label(
            header_frame,
            text="📦 Pending Purchase Orders",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(side="left")

        tk.Label(
            header_frame,
            text="Orders placed to publishers for restocking inventory",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack(side="left", padx=15)

        # Treeview
        tree_frame = tk.Frame(orders_frame, bg=COLORS['border'])
        tree_frame.pack(fill="both", expand=True, padx=10)

        columns = ("ID", "ISBN", "Title", "Quantity", "Date", "Publisher")
        self.orders_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=18)

        self.orders_tree.heading("ID", text="Order ID")
        self.orders_tree.heading("ISBN", text="ISBN")
        self.orders_tree.heading("Title", text="Book Title")
        self.orders_tree.heading("Quantity", text="Qty")
        self.orders_tree.heading("Date", text="Date")
        self.orders_tree.heading("Publisher", text="Publisher")

        self.orders_tree.column("ID", width=70)
        self.orders_tree.column("ISBN", width=130)
        self.orders_tree.column("Title", width=200)
        self.orders_tree.column("Quantity", width=60)
        self.orders_tree.column("Date", width=100)
        self.orders_tree.column("Publisher", width=180)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)

        self.orders_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Buttons
        btn_frame = tk.Frame(orders_frame, bg=COLORS['bg_dark'])
        btn_frame.pack(fill="x", padx=10, pady=15)

        HoverButton(
            btn_frame,
            text="🔄 REFRESH",
            command=self.refresh_orders,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            padx=20,
            pady=10
        ).pack(side="left", padx=(0, 10))

        HoverButton(
            btn_frame,
            text="✅ CONFIRM SELECTED ORDER",
            command=self.confirm_order,
            bg=COLORS['accent_success'],
            hover_bg='#00e676',
            padx=20,
            pady=10
        ).pack(side="left")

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

        # Report selection card
        select_card = CardFrame(reports_frame)
        select_card.pack(fill="x", padx=10, pady=10)

        tk.Label(
            select_card,
            text="📊 Select Report Type",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 15))

        # Report type buttons
        btn_frame = tk.Frame(select_card, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x")

        self.report_var = tk.StringVar(value="monthly_sales")

        report_buttons = [
            ("📅 Monthly Sales", "monthly_sales"),
            ("📆 Daily Sales", "daily_sales"),
            ("👥 Top 5 Customers", "top_customers"),
            ("📚 Top 10 Books", "top_books"),
            ("📦 Order Count", "order_count"),
            ("⚠️ Low Stock", "low_stock"),
        ]

        for text, value in report_buttons:
            btn = HoverButton(
                btn_frame,
                text=text,
                command=lambda v=value: self.select_report(v),
                bg=COLORS['bg_light'] if value != "monthly_sales" else COLORS['accent_primary'],
                hover_bg=COLORS['accent_hover'],
                padx=12,
                pady=8,
                font=('Segoe UI', 9)
            )
            btn.pack(side="left", padx=(0, 8))
            btn.report_value = value

        self.report_buttons = btn_frame.winfo_children()

        # Parameters frame
        params_card = CardFrame(reports_frame)
        params_card.pack(fill="x", padx=10, pady=(0, 10))

        tk.Label(
            params_card,
            text="⚙️ Parameters",
            font=FONTS['subheading'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(anchor="w", pady=(0, 10))

        self.params_frame = tk.Frame(params_card, bg=COLORS['bg_card'])
        self.params_frame.pack(fill="x")

        HoverButton(
            params_card,
            text="📊 GENERATE REPORT",
            command=self.generate_report,
            padx=25,
            pady=10
        ).pack(pady=(15, 0))

        # Results frame
        results_label = tk.Label(
            reports_frame,
            text="📋 Report Results",
            font=FONTS['subheading'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        results_label.pack(anchor="w", padx=10, pady=(10, 5))

        # Text widget for results
        text_frame = tk.Frame(reports_frame, bg=COLORS['border'])
        text_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.report_text = create_styled_text(text_frame, height=15, width=80)
        scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=scrollbar.set)

        self.report_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Initialize params
        self.update_report_params()

    def select_report(self, report_type):
        """Select report type and update UI."""
        self.report_var.set(report_type)

        # Update button styles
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

        if report_type == "monthly_sales":
            tk.Label(
                self.params_frame,
                text="Year:",
                font=FONTS['body'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(side="left", padx=(0, 5))

            self.year_entry = ModernEntry(self.params_frame, width=8)
            self.year_entry.pack(side="left", padx=5, ipady=4)
            self.year_entry.insert(0, str(datetime.now().year))

            tk.Label(
                self.params_frame,
                text="Month:",
                font=FONTS['body'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(side="left", padx=(15, 5))

            self.month_entry = ModernEntry(self.params_frame, width=5)
            self.month_entry.pack(side="left", padx=5, ipady=4)
            self.month_entry.insert(0, str(datetime.now().month))

        elif report_type == "daily_sales":
            tk.Label(
                self.params_frame,
                text="Date (YYYY-MM-DD):",
                font=FONTS['body'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_secondary']
            ).pack(side="left", padx=(0, 5))

            self.date_entry = ModernEntry(self.params_frame, width=15)
            self.date_entry.pack(side="left", padx=5, ipady=4)
            self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        else:
            tk.Label(
                self.params_frame,
                text="No parameters needed for this report",
                font=FONTS['small'],
                bg=COLORS['bg_card'],
                fg=COLORS['text_muted']
            ).pack(side="left")

    def generate_report(self):
        """Generate selected report."""
        report_type = self.report_var.get()
        self.report_text.delete(1.0, tk.END)

        try:
            if report_type == "monthly_sales":
                year = int(self.year_entry.get())
                month = int(self.month_entry.get())
                result = ReportQueries.monthly_sales(year, month)

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📅 MONTHLY SALES REPORT ({year}-{month:02d})\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if result and 'error' not in result:
                    self.report_text.insert(tk.END, f"  📦 Total Orders:    {result.get('TotalOrders', 0)}\n")
                    self.report_text.insert(tk.END, f"  💰 Total Revenue:   ${result.get('TotalRevenue', 0):.2f}\n")
                    self.report_text.insert(tk.END, f"  📚 Books Sold:      {result.get('TotalBooksSold', 0)}\n")
                else:
                    self.report_text.insert(tk.END, "  No sales data for this period\n")

            elif report_type == "daily_sales":
                date = self.date_entry.get()
                results = ReportQueries.daily_sales(date)

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📆 DAILY SALES REPORT ({date})\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for order in results:
                        self.report_text.insert(tk.END, f"  🧾 Order #{order['OrderID']}\n")
                        self.report_text.insert(tk.END, f"     Customer: {order['FName']} {order['LName']}\n")
                        self.report_text.insert(tk.END, f"     Items: {order['ItemsCount']}\n")
                        self.report_text.insert(tk.END, f"     Total: ${order['TotalAmount']:.2f}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No sales on this date\n")

            elif report_type == "top_customers":
                results = ReportQueries.top_5_customers()

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  👥 TOP 5 CUSTOMERS\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for i, customer in enumerate(results, 1):
                        self.report_text.insert(tk.END,
                                                f"  {'🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else '  ' + str(i) + '.'} {customer['FName']} {customer['LName']}\n")
                        self.report_text.insert(tk.END, f"      📧 {customer['Email']}\n")
                        self.report_text.insert(tk.END, f"      📦 Orders: {customer['TotalOrders']}\n")
                        self.report_text.insert(tk.END, f"      💰 Total Spent: ${customer['TotalSpent']:.2f}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No customer data available\n")

            elif report_type == "top_books":
                results = ReportQueries.top_10_books()

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📚 TOP 10 SELLING BOOKS\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for i, book in enumerate(results, 1):
                        medal = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f"  {i}."
                        self.report_text.insert(tk.END, f"  {medal} {book['Title']}\n")
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}\n")
                        self.report_text.insert(tk.END, f"      Category: {book['Category']}\n")
                        self.report_text.insert(tk.END, f"      📦 Sold: {book['TotalSold']}\n")
                        self.report_text.insert(tk.END, f"      💰 Revenue: ${book['TotalRevenue']:.2f}\n\n")
                else:
                    self.report_text.insert(tk.END, "  No sales data available\n")

            elif report_type == "order_count":
                results = ReportQueries.purchase_order_count()

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  📦 PURCHASE ORDER COUNT\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for status, count in results.items():
                        icon = '⏳' if status == 'Pending' else '✅'
                        self.report_text.insert(tk.END, f"  {icon} {status}: {count} orders\n")
                else:
                    self.report_text.insert(tk.END, "  No purchase orders\n")

            elif report_type == "low_stock":
                results = ReportQueries.get_low_stock_books()

                self.report_text.insert(tk.END, f"{'═' * 50}\n")
                self.report_text.insert(tk.END, f"  ⚠️ LOW STOCK BOOKS\n")
                self.report_text.insert(tk.END, f"{'═' * 50}\n\n")

                if results:
                    for book in results:
                        self.report_text.insert(tk.END, f"  ⚠️ {book['Title']}\n")
                        self.report_text.insert(tk.END, f"      ISBN: {book['ISBN']}\n")
                        self.report_text.insert(tk.END,
                                                f"      📦 Stock: {book['StockQuantity']} / Threshold: {book['ThresholdQuantity']}\n")
                        self.report_text.insert(tk.END, f"      ❗ Needed: {book['Needed']}\n")
                        self.report_text.insert(tk.END, f"      🏢 Publisher: {book['Publisher']}\n\n")
                else:
                    self.report_text.insert(tk.END, "  ✅ All books are well stocked!\n")

        except Exception as e:
            self.report_text.insert(tk.END, f"  ❌ Error generating report: {str(e)}\n")
