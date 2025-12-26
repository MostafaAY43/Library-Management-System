# app.py

import tkinter as tk
from tkinter import ttk, messagebox
from session import Session
from styles import COLORS, FONTS, apply_dark_theme
from gui.login_frame import LoginFrame
from gui.admin_dashboard import AdminDashboard
from gui.customer_dashboard import CustomerDashboard


class BookstoreApp:
    """Main application class."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("📚 Bookstore Management System")
        self.root.geometry("1100x750")
        self.root.minsize(900, 650)

        # Set window icon background
        self.root.configure(bg=COLORS['bg_dark'])

        # Apply dark theme
        apply_dark_theme(self.root)

        # Center window on screen
        self.center_window()

        # Container for all frames
        self.container = tk.Frame(self.root, bg=COLORS['bg_dark'])
        self.container.pack(fill="both", expand=True)

        # Dictionary to hold all frames
        self.frames = {}

        # Show login frame first
        self.show_login()

    def center_window(self):
        """Center the window on screen."""
        self.root.update_idletasks()
        width = 1100
        height = 750
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def clear_container(self):
        """Remove all widgets from container."""
        for widget in self.container.winfo_children():
            widget.destroy()
        self.frames.clear()

    def show_login(self):
        """Show login frame."""
        self.clear_container()
        self.root.title("📚 Bookstore - Login")
        login_frame = LoginFrame(self.container, self)
        login_frame.pack(fill="both", expand=True)
        self.frames['login'] = login_frame

    def show_admin_dashboard(self):
        """Show admin dashboard."""
        self.clear_container()
        self.root.title(f"📚 Bookstore Admin - {Session.get_full_name()}")
        dashboard = AdminDashboard(self.container, self)
        dashboard.pack(fill="both", expand=True)
        self.frames['admin'] = dashboard

    def show_customer_dashboard(self):
        """Show customer dashboard."""
        self.clear_container()
        self.root.title(f"📚 Bookstore - {Session.get_full_name()}")
        dashboard = CustomerDashboard(self.container, self)
        dashboard.pack(fill="both", expand=True)
        self.frames['customer'] = dashboard

    def logout(self):
        """Handle logout."""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            Session.logout()
            self.show_login()

    def on_login_success(self):
        """Called after successful login."""
        if Session.is_admin():
            self.show_admin_dashboard()
        else:
            self.show_customer_dashboard()

    def run(self):
        """Start the application."""
        self.root.mainloop()


if __name__ == "__main__":
    app = BookstoreApp()
    app.run()