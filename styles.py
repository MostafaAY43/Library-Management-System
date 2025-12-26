# styles.py

import tkinter as tk
from tkinter import ttk

# ==================== COLOR PALETTE ====================
COLORS = {
    # Background colors
    'bg_dark': '#1a1a2e',  # Main background
    'bg_medium': '#16213e',  # Secondary background
    'bg_light': '#0f3460',  # Lighter sections
    'bg_card': '#1f2940',  # Card/frame background

    # Accent colors
    'accent_primary': '#e94560',  # Primary accent (red/pink)
    'accent_secondary': '#0f9b8e',  # Secondary accent (teal)
    'accent_hover': '#ff6b6b',  # Hover state
    'accent_success': '#00d26a',  # Success green
    'accent_warning': '#ffc107',  # Warning yellow
    'accent_danger': '#ff4757',  # Danger red

    # Text colors
    'text_primary': '#ffffff',  # Primary text
    'text_secondary': '#a0a0a0',  # Secondary text
    'text_muted': '#6c757d',  # Muted text
    'text_dark': '#1a1a2e',  # Dark text (for light backgrounds)

    # Border colors
    'border': '#2d3748',  # Default border
    'border_light': '#4a5568',  # Lighter border

    # Input colors
    'input_bg': '#2d3748',  # Input background
    'input_fg': '#ffffff',  # Input text
    'input_border': '#4a5568',  # Input border
    'input_focus': '#e94560',  # Input focus border

    # Table colors
    'table_bg': '#1f2940',  # Table background
    'table_alt': '#16213e',  # Alternate row
    'table_selected': '#0f3460',  # Selected row
    'table_header': '#0f3460',  # Header background
}

# ==================== FONTS ====================
FONTS = {
    'heading_large': ('Segoe UI', 28, 'bold'),
    'heading': ('Segoe UI', 18, 'bold'),
    'subheading': ('Segoe UI', 14, 'bold'),
    'body': ('Segoe UI', 11),
    'body_bold': ('Segoe UI', 11, 'bold'),
    'small': ('Segoe UI', 9),
    'button': ('Segoe UI', 10, 'bold'),
    'input': ('Segoe UI', 11),
    'monospace': ('Consolas', 10),
}


# ==================== STYLE CONFIGURATION ====================
def apply_dark_theme(root):
    """Apply dark theme to the application."""

    # Configure root window
    root.configure(bg=COLORS['bg_dark'])

    # Create style object
    style = ttk.Style()

    # Use clam theme as base (most customizable)
    style.theme_use('clam')

    # ===== GENERAL STYLES =====
    style.configure('.',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body']
                    )

    # ===== FRAME STYLES =====
    style.configure('TFrame',
                    background=COLORS['bg_dark']
                    )

    style.configure('Card.TFrame',
                    background=COLORS['bg_card']
                    )

    style.configure('Dark.TFrame',
                    background=COLORS['bg_medium']
                    )

    # ===== LABEL STYLES =====
    style.configure('TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body']
                    )

    style.configure('Title.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['heading_large']
                    )

    style.configure('Heading.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['heading']
                    )

    style.configure('Subheading.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['subheading']
                    )

    style.configure('Muted.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_secondary'],
                    font=FONTS['small']
                    )

    style.configure('Card.TLabel',
                    background=COLORS['bg_card'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body']
                    )

    style.configure('Accent.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_primary'],
                    font=FONTS['body_bold']
                    )

    # ===== BUTTON STYLES =====
    style.configure('TButton',
                    background=COLORS['accent_primary'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 10),
                    borderwidth=0
                    )

    style.map('TButton',
              background=[
                  ('active', COLORS['accent_hover']),
                  ('pressed', COLORS['accent_primary'])
              ],
              foreground=[
                  ('active', COLORS['text_primary'])
              ]
              )

    # Primary Button
    style.configure('Primary.TButton',
                    background=COLORS['accent_primary'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 12)
                    )

    style.map('Primary.TButton',
              background=[
                  ('active', COLORS['accent_hover']),
                  ('pressed', COLORS['accent_primary'])
              ]
              )

    # Secondary Button
    style.configure('Secondary.TButton',
                    background=COLORS['bg_light'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 10)
                    )

    style.map('Secondary.TButton',
              background=[
                  ('active', COLORS['border_light']),
                  ('pressed', COLORS['bg_light'])
              ]
              )

    # Success Button
    style.configure('Success.TButton',
                    background=COLORS['accent_success'],
                    foreground=COLORS['text_dark'],
                    font=FONTS['button'],
                    padding=(20, 10)
                    )

    style.map('Success.TButton',
              background=[
                  ('active', '#00e676'),
                  ('pressed', COLORS['accent_success'])
              ]
              )

    # Danger Button
    style.configure('Danger.TButton',
                    background=COLORS['accent_danger'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 10)
                    )

    style.map('Danger.TButton',
              background=[
                  ('active', '#ff6b81'),
                  ('pressed', COLORS['accent_danger'])
              ]
              )

    # Outline Button
    style.configure('Outline.TButton',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_primary'],
                    font=FONTS['button'],
                    padding=(20, 10)
                    )

    style.map('Outline.TButton',
              background=[
                  ('active', COLORS['bg_light'])
              ]
              )

    # ===== ENTRY STYLES =====
    style.configure('TEntry',
                    fieldbackground=COLORS['input_bg'],
                    foreground=COLORS['input_fg'],
                    insertcolor=COLORS['text_primary'],
                    font=FONTS['input'],
                    padding=10
                    )

    style.map('TEntry',
              fieldbackground=[
                  ('focus', COLORS['bg_light'])
              ]
              )

    # ===== COMBOBOX STYLES =====
    style.configure('TCombobox',
                    fieldbackground=COLORS['input_bg'],
                    background=COLORS['input_bg'],
                    foreground=COLORS['input_fg'],
                    arrowcolor=COLORS['text_primary'],
                    font=FONTS['input'],
                    padding=8
                    )

    style.map('TCombobox',
              fieldbackground=[
                  ('focus', COLORS['bg_light'])
              ],
              background=[
                  ('active', COLORS['bg_light'])
              ]
              )

    # ===== SPINBOX STYLES =====
    style.configure('TSpinbox',
                    fieldbackground=COLORS['input_bg'],
                    background=COLORS['input_bg'],
                    foreground=COLORS['input_fg'],
                    arrowcolor=COLORS['text_primary'],
                    font=FONTS['input'],
                    padding=8
                    )

    # ===== NOTEBOOK (TABS) STYLES =====
    style.configure('TNotebook',
                    background=COLORS['bg_dark'],
                    borderwidth=0,
                    tabmargins=[0, 0, 0, 0]
                    )

    style.configure('TNotebook.Tab',
                    background=COLORS['bg_medium'],
                    foreground=COLORS['text_secondary'],
                    font=FONTS['body_bold'],
                    padding=(20, 12),
                    borderwidth=0
                    )

    style.map('TNotebook.Tab',
              background=[
                  ('selected', COLORS['bg_light']),
                  ('active', COLORS['bg_card'])
              ],
              foreground=[
                  ('selected', COLORS['accent_primary']),
                  ('active', COLORS['text_primary'])
              ],
              expand=[
                  ('selected', [0, 0, 0, 2])
              ]
              )

    # ===== TREEVIEW STYLES =====
    style.configure('Treeview',
                    background=COLORS['table_bg'],
                    foreground=COLORS['text_primary'],
                    fieldbackground=COLORS['table_bg'],
                    font=FONTS['body'],
                    rowheight=35,
                    borderwidth=0
                    )

    style.configure('Treeview.Heading',
                    background=COLORS['table_header'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body_bold'],
                    padding=10,
                    borderwidth=0
                    )

    style.map('Treeview',
              background=[
                  ('selected', COLORS['accent_primary'])
              ],
              foreground=[
                  ('selected', COLORS['text_primary'])
              ]
              )

    style.map('Treeview.Heading',
              background=[
                  ('active', COLORS['bg_light'])
              ]
              )

    # ===== SCROLLBAR STYLES =====
    style.configure('TScrollbar',
                    background=COLORS['bg_medium'],
                    troughcolor=COLORS['bg_dark'],
                    borderwidth=0,
                    arrowsize=0
                    )

    style.map('TScrollbar',
              background=[
                  ('active', COLORS['bg_light']),
                  ('pressed', COLORS['accent_primary'])
              ]
              )

    # Vertical Scrollbar
    style.configure('Vertical.TScrollbar',
                    background=COLORS['bg_light'],
                    troughcolor=COLORS['bg_medium'],
                    width=12
                    )

    # ===== LABELFRAME STYLES =====
    style.configure('TLabelframe',
                    background=COLORS['bg_card'],
                    foreground=COLORS['text_primary'],
                    borderwidth=2,
                    relief='flat'
                    )

    style.configure('TLabelframe.Label',
                    background=COLORS['bg_card'],
                    foreground=COLORS['accent_primary'],
                    font=FONTS['subheading']
                    )

    # ===== SEPARATOR STYLES =====
    style.configure('TSeparator',
                    background=COLORS['border']
                    )

    # ===== RADIOBUTTON STYLES =====
    style.configure('TRadiobutton',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body'],
                    indicatorcolor=COLORS['accent_primary']
                    )

    style.map('TRadiobutton',
              background=[
                  ('active', COLORS['bg_dark'])
              ],
              indicatorcolor=[
                  ('selected', COLORS['accent_primary'])
              ]
              )

    # ===== CHECKBUTTON STYLES =====
    style.configure('TCheckbutton',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body']
                    )

    style.map('TCheckbutton',
              background=[
                  ('active', COLORS['bg_dark'])
              ]
              )

    # ===== PROGRESSBAR STYLES =====
    style.configure('TProgressbar',
                    background=COLORS['accent_primary'],
                    troughcolor=COLORS['bg_medium'],
                    borderwidth=0,
                    thickness=8
                    )

    return style


# ==================== CUSTOM WIDGETS ====================

class HoverButton(tk.Button):
    """Custom button with hover effects."""

    def __init__(self, parent, **kwargs):
        # Extract custom colors
        self.default_bg = kwargs.pop('bg', COLORS['accent_primary'])
        self.hover_bg = kwargs.pop('hover_bg', COLORS['accent_hover'])
        self.active_bg = kwargs.pop('active_bg', COLORS['accent_primary'])

        # Default configuration
        kwargs.setdefault('fg', COLORS['text_primary'])
        kwargs.setdefault('font', FONTS['button'])
        kwargs.setdefault('bd', 0)
        kwargs.setdefault('padx', 20)
        kwargs.setdefault('pady', 10)
        kwargs.setdefault('cursor', 'hand2')
        kwargs.setdefault('activebackground', self.active_bg)
        kwargs.setdefault('activeforeground', COLORS['text_primary'])

        super().__init__(parent, bg=self.default_bg, **kwargs)

        # Bind hover events
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)

    def _on_enter(self, event):
        self.configure(bg=self.hover_bg)

    def _on_leave(self, event):
        self.configure(bg=self.default_bg)


class ModernEntry(tk.Entry):
    """Custom entry with modern styling."""

    def __init__(self, parent, placeholder='', **kwargs):
        self.placeholder = placeholder
        self.placeholder_color = COLORS['text_muted']
        self.default_fg = kwargs.pop('fg', COLORS['input_fg'])

        kwargs.setdefault('bg', COLORS['input_bg'])
        kwargs.setdefault('font', FONTS['input'])
        kwargs.setdefault('bd', 0)
        kwargs.setdefault('insertbackground', COLORS['text_primary'])
        kwargs.setdefault('highlightthickness', 2)
        kwargs.setdefault('highlightbackground', COLORS['border'])
        kwargs.setdefault('highlightcolor', COLORS['accent_primary'])

        super().__init__(parent, fg=self.default_fg, **kwargs)

        # Add padding frame effect
        self.configure(relief='flat')

        # Placeholder functionality
        if placeholder:
            self._add_placeholder()
            self.bind('<FocusIn>', self._on_focus_in)
            self.bind('<FocusOut>', self._on_focus_out)

    def _add_placeholder(self):
        self.insert(0, self.placeholder)
        self.configure(fg=self.placeholder_color)

    def _on_focus_in(self, event):
        if self.get() == self.placeholder:
            self.delete(0, tk.END)
            self.configure(fg=self.default_fg)

    def _on_focus_out(self, event):
        if not self.get():
            self._add_placeholder()

    def get_value(self):
        """Get value, ignoring placeholder."""
        value = self.get()
        return '' if value == self.placeholder else value


class ModernPasswordEntry(ModernEntry):
    """Password entry with show/hide toggle."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.show_password = False
        self._original_show = kwargs.get('show', '•')
        self.configure(show=self._original_show)

    def toggle_visibility(self):
        self.show_password = not self.show_password
        self.configure(show='' if self.show_password else self._original_show)


class StyledFrame(ttk.Frame):
    """Frame with custom background color support."""

    def __init__(self, parent, bg_color=None, **kwargs):
        super().__init__(parent, **kwargs)

        if bg_color:
            style_name = f'Custom{id(self)}.TFrame'
            style = ttk.Style()
            style.configure(style_name, background=bg_color)
            self.configure(style=style_name)


class CardFrame(tk.Frame):
    """Modern card-style frame."""

    def __init__(self, parent, **kwargs):
        kwargs.setdefault('bg', COLORS['bg_card'])
        kwargs.setdefault('padx', 20)
        kwargs.setdefault('pady', 20)
        kwargs.setdefault('highlightthickness', 1)
        kwargs.setdefault('highlightbackground', COLORS['border'])

        super().__init__(parent, **kwargs)


# ==================== HELPER FUNCTIONS ====================

def create_styled_label(parent, text, style='body', **kwargs):
    """Create a styled label."""
    font = FONTS.get(style, FONTS['body'])

    return tk.Label(
        parent,
        text=text,
        font=font,
        bg=kwargs.pop('bg', COLORS['bg_dark']),
        fg=kwargs.pop('fg', COLORS['text_primary']),
        **kwargs
    )


def create_styled_text(parent, **kwargs):
    """Create a styled text widget."""
    kwargs.setdefault('bg', COLORS['input_bg'])
    kwargs.setdefault('fg', COLORS['text_primary'])
    kwargs.setdefault('font', FONTS['monospace'])
    kwargs.setdefault('bd', 0)
    kwargs.setdefault('padx', 10)
    kwargs.setdefault('pady', 10)
    kwargs.setdefault('insertbackground', COLORS['text_primary'])
    kwargs.setdefault('selectbackground', COLORS['accent_primary'])
    kwargs.setdefault('highlightthickness', 1)
    kwargs.setdefault('highlightbackground', COLORS['border'])
    kwargs.setdefault('highlightcolor', COLORS['accent_primary'])

    return tk.Text(parent, **kwargs)


def configure_treeview_tags(treeview):
    """Configure common treeview tags for status colors."""
    treeview.tag_configure('Pending', background=COLORS['accent_warning'], foreground=COLORS['text_dark'])
    treeview.tag_configure('Confirmed', background=COLORS['accent_success'], foreground=COLORS['text_dark'])
    treeview.tag_configure('low_stock', background=COLORS['accent_danger'], foreground=COLORS['text_primary'])
    treeview.tag_configure('alt', background=COLORS['table_alt'])