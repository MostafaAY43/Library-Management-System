import tkinter as tk
from services.customer_service import CustomerService
from session import Session
from styles import (
    COLORS, FONTS,
    HoverButton, ModernEntry,
    create_divider_with_text,
)


class LoginFrame(tk.Frame):
    """Login and Registration frame with modern dark theme."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg_dark'])
        self.app = app

        # Configure grid for centering
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Main container centered
        self.main_container = tk.Frame(self, bg=COLORS['bg_dark'])
        self.main_container.grid(row=0, column=0)

        # Show login form by default
        self.show_login_form()

    def clear_form(self):
        """Clear all widgets from main container."""
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_login_form(self):
        """Display login form."""
        self.clear_form()

        # ===== LOGO & BRANDING SECTION =====
        brand_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        brand_frame.pack(pady=(0, 40))

        # Animated-style logo container
        logo_container = tk.Frame(brand_frame, bg=COLORS['bg_dark'])
        logo_container.pack()

        # Glowing effect frame behind logo
        glow_frame = tk.Frame(
            logo_container,
            bg=COLORS['bg_medium'],
            highlightthickness=2,
            highlightbackground=COLORS['accent_primary'],
            highlightcolor=COLORS['accent_primary']
        )
        glow_frame.pack(padx=3, pady=3)

        # Book emoji as logo with gradient-like background
        logo_inner = tk.Frame(glow_frame, bg=COLORS['bg_card'])
        logo_inner.pack(padx=20, pady=15)

        logo_label = tk.Label(
            logo_inner,
            text="📚",
            font=('Segoe UI Emoji', 52),
            bg=COLORS['bg_card'],
            fg=COLORS['text_primary']
        )
        logo_label.pack()

        # App name with gradient-like effect (using accent color)
        title_frame = tk.Frame(brand_frame, bg=COLORS['bg_dark'])
        title_frame.pack(pady=(20, 0))

        title = tk.Label(
            title_frame,
            text="BOOKSTORE",
            font=('Segoe UI', 38, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        )
        title.pack()

        # Accent line under title
        accent_line = tk.Frame(
            title_frame,
            bg=COLORS['accent_primary'],
            height=3,
            width=100
        )
        accent_line.pack(pady=(8, 0))

        # Subtitle
        subtitle = tk.Label(
            brand_frame,
            text="Welcome back! Sign in to continue.",
            font=FONTS['body_large'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        )
        subtitle.pack(pady=(15, 0))

        # ===== LOGIN CARD =====
        login_card = tk.Frame(
            self.main_container,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border'],
            highlightcolor=COLORS['border']
        )
        login_card.pack(padx=20, pady=10)

        # Inner padding frame
        card_inner = tk.Frame(login_card, bg=COLORS['bg_card'])
        card_inner.pack(padx=40, pady=35)

        # Username field
        username_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        username_frame.pack(fill="x", pady=(0, 20))

        username_label_frame = tk.Frame(username_frame, bg=COLORS['bg_card'])
        username_label_frame.pack(fill="x", pady=(0, 8))

        tk.Label(
            username_label_frame,
            text="👤",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(side="left")

        tk.Label(
            username_label_frame,
            text="USERNAME",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(8, 0))

        self.username_entry = ModernEntry(username_frame, width=35)
        self.username_entry.pack(fill="x", ipady=10)

        # Password field
        password_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        password_frame.pack(fill="x", pady=(0, 25))

        password_label_frame = tk.Frame(password_frame, bg=COLORS['bg_card'])
        password_label_frame.pack(fill="x", pady=(0, 8))

        tk.Label(
            password_label_frame,
            text="🔒",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_primary']
        ).pack(side="left")

        tk.Label(
            password_label_frame,
            text="PASSWORD",
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(8, 0))

        # Password entry with show/hide toggle
        password_entry_frame = tk.Frame(password_frame, bg=COLORS['bg_card'])
        password_entry_frame.pack(fill="x")

        self.password_entry = ModernEntry(password_entry_frame, width=35, show="●")
        self.password_entry.pack(side="left", fill="x", expand=True, ipady=10)

        self.show_password = False
        self.toggle_btn = tk.Button(
            password_entry_frame,
            text="👁",
            font=FONTS['body'],
            bg=COLORS['input_bg'],
            fg=COLORS['text_muted'],
            bd=0,
            padx=12,
            pady=8,
            cursor='hand2',
            activebackground=COLORS['input_bg'],
            command=self._toggle_password_visibility
        )
        self.toggle_btn.pack(side="right", padx=(5, 0), ipady=2)

        # Bind Enter key
        self.password_entry.bind("<Return>", lambda e: self.handle_login())
        self.username_entry.bind("<Return>", lambda e: self.password_entry.focus())

        # Login button - full width, prominent
        login_btn = HoverButton(
            card_inner,
            text="SIGN IN",
            command=self.handle_login,
            bg=COLORS['accent_primary'],
            hover_bg=COLORS['accent_hover'],
            fg=COLORS['text_primary'],
            font=FONTS['button_large'],
            pady=14,
            padx=30,
            cursor='hand2'
        )
        login_btn.pack(fill="x", pady=(10, 0))

        # Divider with text
        divider = create_divider_with_text(
            card_inner,
            text="OR",
            bg=COLORS['bg_card']
        )
        divider.pack(fill="x", pady=25)

        # Register section
        register_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        register_frame.pack(fill="x")

        tk.Label(
            register_frame,
            text="Don't have an account?",
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        ).pack()

        register_btn = HoverButton(
            register_frame,
            text="CREATE NEW ACCOUNT",
            command=self.show_register_form,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            fg=COLORS['text_primary'],
            font=FONTS['button'],
            pady=12,
            padx=25
        )
        register_btn.pack(fill="x", pady=(12, 0))

        # Footer
        footer_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        footer_frame.pack(pady=(30, 0))

        tk.Label(
            footer_frame,
            text="© 2024 Bookstore. All rights reserved.",
            font=FONTS['tiny'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack()

        # Focus on username
        self.username_entry.focus()

    def _toggle_password_visibility(self):
        """Toggle password visibility."""
        self.show_password = not self.show_password
        if self.show_password:
            self.password_entry.configure(show='')
            self.toggle_btn.configure(text='🙈')
        else:
            self.password_entry.configure(show='●')
            self.toggle_btn.configure(text='👁')

    def show_register_form(self):
        """Display registration form."""
        self.clear_form()

        # ===== HEADER SECTION =====
        header_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        header_frame.pack(pady=(0, 30))

        # Back button row
        back_row = tk.Frame(header_frame, bg=COLORS['bg_dark'])
        back_row.pack(fill="x", pady=(0, 15))

        back_btn = HoverButton(
            back_row,
            text="← Back to Login",
            command=self.show_login_form,
            bg=COLORS['bg_dark'],
            hover_bg=COLORS['bg_hover'],
            fg=COLORS['text_secondary'],
            font=FONTS['body'],
            padx=0,
            pady=5
        )
        back_btn.pack(side="left")

        # Title with icon
        title_row = tk.Frame(header_frame, bg=COLORS['bg_dark'])
        title_row.pack()

        tk.Label(
            title_row,
            text="📝",
            font=('Segoe UI Emoji', 36),
            bg=COLORS['bg_dark'],
            fg=COLORS['accent_primary']
        ).pack(side="left", padx=(0, 15))

        title_text_frame = tk.Frame(title_row, bg=COLORS['bg_dark'])
        title_text_frame.pack(side="left")

        tk.Label(
            title_text_frame,
            text="Create Account",
            font=FONTS['heading_large'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_primary']
        ).pack(anchor="w")

        tk.Label(
            title_text_frame,
            text="Fill in your details to get started",
            font=FONTS['body'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_secondary']
        ).pack(anchor="w", pady=(5, 0))

        # ===== REGISTRATION CARD =====
        register_card = tk.Frame(
            self.main_container,
            bg=COLORS['bg_card'],
            highlightthickness=1,
            highlightbackground=COLORS['border'],
            highlightcolor=COLORS['border']
        )
        register_card.pack(padx=20, pady=10)

        # Inner padding
        card_inner = tk.Frame(register_card, bg=COLORS['bg_card'])
        card_inner.pack(padx=35, pady=30)

        # ===== FORM IN TWO COLUMNS =====
        form_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        form_frame.pack(fill="both", expand=True)

        # Left column
        left_col = tk.Frame(form_frame, bg=COLORS['bg_card'])
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 20))

        # Right column
        right_col = tk.Frame(form_frame, bg=COLORS['bg_card'])
        right_col.pack(side="right", fill="both", expand=True, padx=(20, 0))

        # Separator line between columns
        separator = tk.Frame(form_frame, bg=COLORS['border'], width=1)
        separator.pack(side="left", fill="y", padx=10)

        # Field definitions with icons
        left_fields = [
            ("👤", "USERNAME", "username", False, True),
            ("🔐", "PASSWORD", "password", True, True),
            ("🔐", "CONFIRM PASSWORD", "confirm_password", True, True),
            ("📛", "FIRST NAME", "fname", False, True),
        ]

        right_fields = [
            ("📛", "LAST NAME", "lname", False, True),
            ("📧", "EMAIL", "email", False, True),
            ("📱", "PHONE", "phone", False, False),
            ("🏠", "ADDRESS", "address", False, False),
        ]

        self.reg_entries = {}

        # Create left column fields
        for icon, label_text, field_name, is_password, required in left_fields:
            self._create_form_field(left_col, icon, label_text, field_name, is_password, required)

        # Create right column fields
        for icon, label_text, field_name, is_password, required in right_fields:
            self._create_form_field(right_col, icon, label_text, field_name, is_password, required)

        # ===== REQUIRED FIELDS NOTE =====
        note_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        note_frame.pack(fill="x", pady=(20, 0))

        tk.Label(
            note_frame,
            text="* Required fields",
            font=FONTS['small'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_muted']
        ).pack(side="left")

        # ===== ACTION BUTTONS =====
        btn_frame = tk.Frame(card_inner, bg=COLORS['bg_card'])
        btn_frame.pack(fill="x", pady=(25, 0))

        # Register button - prominent
        register_btn = HoverButton(
            btn_frame,
            text="✨ CREATE ACCOUNT",
            command=self.handle_register,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            fg=COLORS['text_primary'],
            font=FONTS['button_large'],
            pady=14,
            padx=30
        )
        register_btn.pack(side="left", fill="x", expand=True, padx=(0, 10))

        # Clear button
        clear_btn = HoverButton(
            btn_frame,
            text="🗑️ Clear",
            command=self._clear_registration_form,
            bg=COLORS['bg_light'],
            hover_bg=COLORS['bg_hover'],
            fg=COLORS['text_secondary'],
            font=FONTS['button'],
            pady=14,
            padx=20
        )
        clear_btn.pack(side="right")

        # ===== FOOTER =====
        footer_frame = tk.Frame(self.main_container, bg=COLORS['bg_dark'])
        footer_frame.pack(pady=(25, 0))

        terms_frame = tk.Frame(footer_frame, bg=COLORS['bg_dark'])
        terms_frame.pack()

        tk.Label(
            terms_frame,
            text="By creating an account, you agree to our ",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['text_muted']
        ).pack(side="left")

        terms_link = tk.Label(
            terms_frame,
            text="Terms of Service",
            font=FONTS['small'],
            bg=COLORS['bg_dark'],
            fg=COLORS['accent_primary'],
            cursor='hand2'
        )
        terms_link.pack(side="left")

    def _create_form_field(self, parent, icon, label_text, field_name, is_password, required):
        """Helper to create a styled form field."""
        frame = tk.Frame(parent, bg=COLORS['bg_card'])
        frame.pack(fill="x", pady=(0, 16))

        # Label row with icon
        label_row = tk.Frame(frame, bg=COLORS['bg_card'])
        label_row.pack(fill="x", pady=(0, 6))

        tk.Label(
            label_row,
            text=icon,
            font=FONTS['body'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_secondary'] if not required else COLORS['accent_primary']
        ).pack(side="left")

        label_with_asterisk = f"{label_text} *" if required else label_text
        tk.Label(
            label_row,
            text=label_with_asterisk,
            font=FONTS['small_bold'],
            bg=COLORS['bg_card'],
            fg=COLORS['text_secondary']
        ).pack(side="left", padx=(6, 0))

        # Entry field
        entry = ModernEntry(frame, width=22, show="●" if is_password else "")
        entry.pack(fill="x", ipady=8)
        self.reg_entries[field_name] = entry

    def _clear_registration_form(self):
        """Clear all registration form fields."""
        for entry in self.reg_entries.values():
            entry.delete(0, tk.END)
        # Focus on first field
        self.reg_entries['username'].focus()

    def handle_login(self):
        """Process login."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        # Validate
        if not username or not password:
            self._show_error_message("Please enter username and password")
            return

        # Show loading state (visual feedback)
        self._show_loading("Signing in...")

        # Attempt login
        success, user_data, message = CustomerService.login(username, password)

        if success:
            Session.login(user_data)
            self._show_success_message(f"Welcome back, {Session.get_full_name()}!")
            self.after(800, self.app.on_login_success)
        else:
            self._show_error_message(message)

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

        # Validate required fields
        if not all([username, password, confirm, fname, lname, email]):
            self._show_error_message("Please fill in all required fields (*)")
            return

        # Validate password match
        if password != confirm:
            self._show_error_message("Passwords do not match")
            self.reg_entries['confirm_password'].focus()
            return

        # Validate password length
        if len(password) < 4:
            self._show_error_message("Password must be at least 4 characters")
            self.reg_entries['password'].focus()
            return

        # Validate email format (basic check)
        if '@' not in email or '.' not in email:
            self._show_error_message("Please enter a valid email address")
            self.reg_entries['email'].focus()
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
            self._show_success_message("Account created successfully!\nPlease sign in with your credentials.")
            self.after(1500, self.show_login_form)
        else:
            self._show_error_message(message)

    def _show_loading(self, message="Loading..."):
        """Show loading indicator (could be expanded with actual animation)."""
        # For now, just update cursor
        self.configure(cursor='wait')
        self.update()

    def _show_error_message(self, message):
        """Show styled error message."""
        self.configure(cursor='')

        # Create custom error dialog
        error_window = tk.Toplevel(self)
        error_window.title("Error")
        error_window.configure(bg=COLORS['bg_card'])
        error_window.resizable(False, False)

        # Center on parent
        error_window.transient(self)
        error_window.grab_set()

        # Content
        content = tk.Frame(error_window, bg=COLORS['bg_card'])
        content.pack(padx=30, pady=25)

        # Icon and title
        header = tk.Frame(content, bg=COLORS['bg_card'])
        header.pack(fill="x", pady=(0, 15))

        tk.Label(
            header,
            text="❌",
            font=('Segoe UI Emoji', 24),
            bg=COLORS['bg_card'],
            fg=COLORS['accent_danger']
        ).pack(side="left")

        tk.Label(
            header,
            text="Error",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_danger']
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
        ok_btn = HoverButton(
            content,
            text="OK",
            command=error_window.destroy,
            bg=COLORS['accent_danger'],
            hover_bg='#f87171',
            fg=COLORS['text_primary'],
            font=FONTS['button'],
            padx=30,
            pady=8
        )
        ok_btn.pack()

        # Center window
        error_window.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - error_window.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - error_window.winfo_height()) // 2
        error_window.geometry(f"+{x}+{y}")

    def _show_success_message(self, message):
        """Show styled success message."""
        self.configure(cursor='')

        # Create custom success dialog
        success_window = tk.Toplevel(self)
        success_window.title("Success")
        success_window.configure(bg=COLORS['bg_card'])
        success_window.resizable(False, False)

        # Center on parent
        success_window.transient(self)
        success_window.grab_set()

        # Content
        content = tk.Frame(success_window, bg=COLORS['bg_card'])
        content.pack(padx=30, pady=25)

        # Icon and title
        header = tk.Frame(content, bg=COLORS['bg_card'])
        header.pack(fill="x", pady=(0, 15))

        tk.Label(
            header,
            text="✅",
            font=('Segoe UI Emoji', 24),
            bg=COLORS['bg_card'],
            fg=COLORS['accent_success']
        ).pack(side="left")

        tk.Label(
            header,
            text="Success",
            font=FONTS['heading_medium'],
            bg=COLORS['bg_card'],
            fg=COLORS['accent_success']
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
        ok_btn = HoverButton(
            content,
            text="Continue",
            command=success_window.destroy,
            bg=COLORS['accent_success'],
            hover_bg=COLORS['gradient_success_end'],
            fg=COLORS['text_primary'],
            font=FONTS['button'],
            padx=30,
            pady=8
        )
        ok_btn.pack()

        # Center window
        success_window.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - success_window.winfo_width()) // 2
        y = self.winfo_rooty() + (self.winfo_height() - success_window.winfo_height()) // 2
        success_window.geometry(f"+{x}+{y}")