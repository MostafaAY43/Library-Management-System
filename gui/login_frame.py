# gui/login_frame.py

import tkinter as tk
from tkinter import ttk, messagebox
from services.customer_service import CustomerService
from session import Session
from styles import COLORS, FONTS, HoverButton, ModernEntry, CardFrame


class LoginFrame(tk.Frame):
    """Login and Registration frame with modern dark theme."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg_dark'])
        self.app = app

        # Main container centered
        self.main_container = tk.Frame(self, bg=COLORS['bg_dark'])
        self.main_container.place(relx=0.5, rely=0.5, anchor="center")

        # Show login form by default
        self.show_login_form()

    def clear_form(self):
        """Clear all widgets from main container."""
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_login_form(self):
        """Display login form."""
        self.clear_form()

        # Logo/Title section
        title_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        title_frame.pack(pady=(0, 30))

        # Book emoji as logo
        logo_label = tk.Label(
            title_frame,
            text="📚",
            font=('Segoe UI', 48),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        logo_label.pack()

        title = tk.Label(
            title_frame,
            text="BOOKSTORE",
            font=('Segoe UI', 32, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        title.pack()

        subtitle = tk.Label(
            title_frame,
            text="Welcome back! Please login to continue.",
            font=FONTS['body'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        )
        subtitle.pack(pady=(5, 0))

        # Login card
        login_card = CardFrame(self.main_container)
        login_card.pack(padx=20, pady=10)

        # Username field
        username_frame = tk.Frame(login_card, bg=COLORS['bg_card'])
        username_frame.pack(fill="x", pady=(0, 15))

        tk.Label(
            username_frame,
            text="USERNAME",
            font=('Segoe UI', 9, 'bold'),
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        self.username_entry = ModernEntry(username_frame, width=35)
        self.username_entry.pack(fill="x", ipady=8)

        # Password field
        password_frame = tk.Frame(login_card, bg=COLORS['bg_card'])
        password_frame.pack(fill="x", pady=(0, 20))

        tk.Label(
            password_frame,
            text="PASSWORD",
            font=('Segoe UI', 9, 'bold'),
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        self.password_entry = ModernEntry(password_frame, width=35, show="•")
        self.password_entry.pack(fill="x", ipady=8)

        # Bind Enter key
        self.password_entry.bind("<Return>", lambda e: self.handle_login())
        self.username_entry.bind("<Return>", lambda e: self.password_entry.focus())

        # Login button
        login_btn = HoverButton(
            login_card,
            text="LOGIN",
            command=self.handle_login,
            width=30,
            pady=12
        )
        login_btn.pack(fill="x", pady=(10, 5))

        # Divider
        divider_frame = tk.Frame(login_card, bg=COLORS['bg_card'])
        divider_frame.pack(fill="x", pady=15)

        tk.Frame(divider_frame, bg=COLORS['border'], height=1).pack(side="left", fill="x", expand=True)
        tk.Label(
            divider_frame,
            text="  OR  ",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        ).pack(side="left")
        tk.Frame(divider_frame, bg=COLORS['border'], height=1).pack(side="left", fill="x", expand=True)

        # Register button
        register_btn = HoverButton(
            login_card,
            text="CREATE NEW ACCOUNT",
            command=self.show_register_form,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            width=30,
            pady=12
        )
        register_btn.pack(fill="x")

        # Focus on username
        self.username_entry.focus()

    def show_register_form(self):
        """Display registration form."""
        self.clear_form()

        # Title section
        title_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        title_frame.pack(pady=(0, 20))

        title = tk.Label(
            title_frame,
            text="📝 Create Account",
            font=('Segoe UI', 28, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        title.pack()

        subtitle = tk.Label(
            title_frame,
            text="Fill in your details to get started",
            font=FONTS['body'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        )
        subtitle.pack(pady=(5, 0))

        # Register card with scrollable content
        register_card = CardFrame(self.main_container)
        register_card.pack(padx=20, pady=10)

        # Create form fields in two columns
        form_frame = tk.Frame(register_card, bg=COLORS['bg_card'])
        form_frame.pack(fill="both", expand=True)

        # Left column
        left_col = tk.Frame(form_frame, bg=COLORS['bg_card'])
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Right column
        right_col = tk.Frame(form_frame, bg=COLORS['bg_card'])
        right_col.pack(side="right", fill="both", expand=True, padx=(10, 0))

        # Field definitions
        left_fields = [
            ("USERNAME *", "username", False),
            ("PASSWORD *", "password", True),
            ("CONFIRM PASSWORD *", "confirm_password", True),
            ("FIRST NAME *", "fname", False),
        ]

        right_fields = [
            ("LAST NAME *", "lname", False),
            ("EMAIL *", "email", False),
            ("PHONE", "phone", False),
            ("ADDRESS", "address", False),
        ]

        self.reg_entries = {}

        # Create left column fields
        for label_text, field_name, is_password in left_fields:
            self._create_form_field(left_col, label_text, field_name, is_password)

        # Create right column fields
        for label_text, field_name, is_password in right_fields:
            self._create_form_field(right_col, label_text, field_name, is_password)

        # Buttons frame
        btn_frame = tk.Frame(register_card, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x", pady=(20, 0))

        # Register button
        register_btn = HoverButton(
            btn_frame,
            text="CREATE ACCOUNT",
            command=self.handle_register,
            bg=COLORS['accent_success'],
            hover_bg='#00e676',
            width=20,
            pady=12
        )
        register_btn.pack(side="left", padx=(0, 10))

        # Back button
        back_btn = HoverButton(
            btn_frame,
            text="← BACK TO LOGIN",
            command=self.show_login_form,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['border_light'],
            width=20,
            pady=12
        )
        back_btn.pack(side="left")

    def _create_form_field(self, parent, label_text, field_name, is_password):
        """Helper to create a form field."""
        frame = tk.Frame(parent, bg=COLORS['bg_card'])
        frame.pack(fill="x", pady=(0, 12))

        tk.Label(
            frame,
            text=label_text,
            font=('Segoe UI', 9, 'bold'),
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(0, 5))

        entry = ModernEntry(frame, width=25, show="•" if is_password else "")
        entry.pack(fill="x", ipady=6)
        self.reg_entries[field_name] = entry

    def handle_login(self):
        """Process login."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        # Validate
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return

        # Attempt login
        success, user_data, message = CustomerService.login(username, password)

        if success:
            Session.login(user_data)
            messagebox.showinfo("Success", f"Welcome, {Session.get_full_name()}!")
            self.app.on_login_success()
        else:
            messagebox.showerror("Login Failed", message)

    def handle_register(self):
        """Process registration."""
        # Get all values
        username = self.reg_entries['username'].get().strip()
        password = self.reg_entries['password'].get()
        confirm = self.reg_entries['confirm_password'].get()
        fname = self.reg_entries['fname'].get().strip()
        lname = self.reg_entries['lname'].get().strip()
        email = self.reg_entries['email'].get().strip()
        phone = self.reg_entries['phone'].get().strip()
        address = self.reg_entries['address'].get().strip()

        # Validate
        if not all([username, password, confirm, fname, lname, email]):
            messagebox.showerror("Error", "Please fill in all required fields (*)")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match")
            return

        if len(password) < 4:
            messagebox.showerror("Error", "Password must be at least 4 characters")
            return

        # Attempt registration
        success, message, user_id = CustomerService.register_customer(
            username=username,
            password=password,
            fname=fname,
            lname=lname,
            email=email,
            phone=phone,
            address=address
        )

        if success:
            messagebox.showinfo("Success", "Account created successfully! Please login.")
            self.show_login_form()
        else:
            messagebox.showerror("Registration Failed", message)