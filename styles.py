import tkinter as tk
from tkinter import ttk

# ==================== COLOR PALETTE ====================
# Modern gradient-inspired dark theme with glassmorphism effects
COLORS = {
    # Background colors - deeper, more sophisticated
    'bg_dark': '#0d1117',  # GitHub-dark inspired main background
    'bg_medium': '#161b22',  # Secondary background
    'bg_light': '#21262d',  # Elevated surfaces
    'bg_card': '#1c2128',  # Card/frame background
    'bg_hover': '#292e36',  # Hover states
    'bg_gradient_start': '#0d1117',  # For gradient effects
    'bg_gradient_end': '#1a1f2e',  # For gradient effects

    # Accent colors - vibrant and modern
    'accent_primary': '#7c3aed',  # Purple (modern, premium feel)
    'accent_secondary': '#06b6d4',  # Cyan/Teal
    'accent_tertiary': '#f59e0b',  # Amber
    'accent_hover': '#8b5cf6',  # Lighter purple for hover
    'accent_success': '#10b981',  # Emerald green
    'accent_warning': '#f59e0b',  # Amber
    'accent_danger': '#ef4444',  # Red
    'accent_info': '#3b82f6',  # Blue

    # Gradient accents
    'gradient_purple_start': '#7c3aed',
    'gradient_purple_end': '#a855f7',
    'gradient_cyan_start': '#06b6d4',
    'gradient_cyan_end': '#22d3ee',
    'gradient_success_start': '#10b981',
    'gradient_success_end': '#34d399',

    # Text colors
    'text_primary': '#f0f6fc',  # Bright white
    'text_secondary': '#8b949e',  # Muted gray
    'text_muted': '#6e7681',  # Even more muted
    'text_dark': '#0d1117',  # For light backgrounds
    'text_accent': '#a5d6ff',  # Accent text (links, highlights)

    # Border colors
    'border': '#30363d',  # Subtle border
    'border_light': '#484f58',  # Lighter border
    'border_focus': '#7c3aed',  # Focus state
    'border_glow': '#7c3aed40',  # Glow effect (with alpha)

    # Input colors
    'input_bg': '#0d1117',  # Input background
    'input_bg_focus': '#161b22',  # Focused input
    'input_fg': '#f0f6fc',  # Input text
    'input_border': '#30363d',  # Input border
    'input_focus': '#7c3aed',  # Input focus border
    'input_placeholder': '#6e7681',  # Placeholder text

    # Table colors
    'table_bg': '#0d1117',  # Table background
    'table_alt': '#161b22',  # Alternate row
    'table_selected': '#7c3aed',  # Selected row
    'table_header': '#21262d',  # Header background
    'table_hover': '#1f2937',  # Row hover

    # Status colors
    'status_online': '#10b981',
    'status_offline': '#6e7681',
    'status_busy': '#f59e0b',
    'status_error': '#ef4444',

    # Shadow colors (for canvas-based shadows)
    'shadow': '#00000040',
    'shadow_light': '#00000020',
    'glow_purple': '#7c3aed30',
    'glow_cyan': '#06b6d430',
}

# ==================== FONTS ====================
FONTS = {
    'heading_xl': ('Segoe UI', 36, 'bold'),
    'heading_large': ('Segoe UI', 28, 'bold'),
    'heading': ('Segoe UI', 20, 'bold'),
    'heading_medium': ('Segoe UI', 16, 'bold'),
    'subheading': ('Segoe UI', 14, 'bold'),
    'body_large': ('Segoe UI', 12),
    'body': ('Segoe UI', 11),
    'body_bold': ('Segoe UI', 11, 'bold'),
    'body_medium': ('Segoe UI', 10),
    'small': ('Segoe UI', 9),
    'small_bold': ('Segoe UI', 9, 'bold'),
    'tiny': ('Segoe UI', 8),
    'button': ('Segoe UI', 10, 'bold'),
    'button_large': ('Segoe UI', 11, 'bold'),
    'input': ('Segoe UI', 11),
    'monospace': ('Cascadia Code', 10),
    'monospace_small': ('Cascadia Code', 9),
    'icon': ('Segoe UI Emoji', 14),
    'icon_large': ('Segoe UI Emoji', 20),
    'icon_xl': ('Segoe UI Emoji', 32),
}

# ==================== SPACING ====================
SPACING = {
    'xs': 4,
    'sm': 8,
    'md': 12,
    'lg': 16,
    'xl': 24,
    'xxl': 32,
    'xxxl': 48,
}

# ==================== BORDER RADIUS (for reference) ====================
RADIUS = {
    'sm': 4,
    'md': 8,
    'lg': 12,
    'xl': 16,
    'full': 9999,
}


# ==================== STYLE CONFIGURATION ====================
def apply_dark_theme(root):
    """Apply modern dark theme to the application."""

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
                    font=FONTS['body'],
                    borderwidth=0,
                    focuscolor=COLORS['accent_primary']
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

    style.configure('Elevated.TFrame',
                    background=COLORS['bg_light']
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

    style.configure('Success.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_success'],
                    font=FONTS['body_bold']
                    )

    style.configure('Warning.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_warning'],
                    font=FONTS['body_bold']
                    )

    style.configure('Danger.TLabel',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_danger'],
                    font=FONTS['body_bold']
                    )

    # ===== BUTTON STYLES =====
    style.configure('TButton',
                    background=COLORS['accent_primary'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 12),
                    borderwidth=0,
                    focuscolor='none'
                    )

    style.map('TButton',
              background=[
                  ('active', COLORS['accent_hover']),
                  ('pressed', COLORS['accent_primary']),
                  ('disabled', COLORS['bg_light'])
              ],
              foreground=[
                  ('active', COLORS['text_primary']),
                  ('disabled', COLORS['text_muted'])
              ]
              )

    # Primary Button
    style.configure('Primary.TButton',
                    background=COLORS['accent_primary'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(24, 14)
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
                    padding=(20, 12)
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
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 12)
                    )

    style.map('Success.TButton',
              background=[
                  ('active', COLORS['gradient_success_end']),
                  ('pressed', COLORS['accent_success'])
              ]
              )

    # Danger Button
    style.configure('Danger.TButton',
                    background=COLORS['accent_danger'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['button'],
                    padding=(20, 12)
                    )

    style.map('Danger.TButton',
              background=[
                  ('active', '#f87171'),
                  ('pressed', COLORS['accent_danger'])
              ]
              )

    # Warning Button
    style.configure('Warning.TButton',
                    background=COLORS['accent_warning'],
                    foreground=COLORS['text_dark'],
                    font=FONTS['button'],
                    padding=(20, 12)
                    )

    style.map('Warning.TButton',
              background=[
                  ('active', '#fbbf24'),
                  ('pressed', COLORS['accent_warning'])
              ]
              )

    # Ghost Button (outline style)
    style.configure('Ghost.TButton',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['accent_primary'],
                    font=FONTS['button'],
                    padding=(20, 12)
                    )

    style.map('Ghost.TButton',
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
                    padding=12,
                    borderwidth=2,
                    relief='flat'
                    )

    style.map('TEntry',
              fieldbackground=[
                  ('focus', COLORS['input_bg_focus']),
                  ('disabled', COLORS['bg_light'])
              ],
              bordercolor=[
                  ('focus', COLORS['accent_primary'])
              ]
              )

    # ===== COMBOBOX STYLES =====
    style.configure('TCombobox',
                    fieldbackground=COLORS['input_bg'],
                    background=COLORS['bg_light'],
                    foreground=COLORS['input_fg'],
                    arrowcolor=COLORS['text_primary'],
                    font=FONTS['input'],
                    padding=10,
                    borderwidth=1
                    )

    style.map('TCombobox',
              fieldbackground=[
                  ('focus', COLORS['input_bg_focus']),
                  ('readonly', COLORS['input_bg'])
              ],
              background=[
                  ('active', COLORS['bg_hover'])
              ],
              arrowcolor=[
                  ('disabled', COLORS['text_muted'])
              ]
              )

    # Combobox dropdown list
    root.option_add('*TCombobox*Listbox.background', COLORS['bg_card'])
    root.option_add('*TCombobox*Listbox.foreground', COLORS['text_primary'])
    root.option_add('*TCombobox*Listbox.selectBackground', COLORS['accent_primary'])
    root.option_add('*TCombobox*Listbox.selectForeground', COLORS['text_primary'])
    root.option_add('*TCombobox*Listbox.font', FONTS['body'])

    # ===== SPINBOX STYLES =====
    style.configure('TSpinbox',
                    fieldbackground=COLORS['input_bg'],
                    background=COLORS['bg_light'],
                    foreground=COLORS['input_fg'],
                    arrowcolor=COLORS['text_primary'],
                    font=FONTS['input'],
                    padding=10,
                    borderwidth=1
                    )

    style.map('TSpinbox',
              fieldbackground=[
                  ('focus', COLORS['input_bg_focus'])
              ]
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
                    padding=(24, 14),
                    borderwidth=0
                    )

    style.map('TNotebook.Tab',
              background=[
                  ('selected', COLORS['bg_dark']),
                  ('active', COLORS['bg_hover'])
              ],
              foreground=[
                  ('selected', COLORS['accent_primary']),
                  ('active', COLORS['text_primary'])
              ],
              expand=[
                  ('selected', [0, 0, 0, 3])
              ]
              )

    # ===== TREEVIEW STYLES =====
    style.configure('Treeview',
                    background=COLORS['table_bg'],
                    foreground=COLORS['text_primary'],
                    fieldbackground=COLORS['table_bg'],
                    font=FONTS['body'],
                    rowheight=40,
                    borderwidth=0
                    )

    style.configure('Treeview.Heading',
                    background=COLORS['table_header'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['small_bold'],
                    padding=(12, 10),
                    borderwidth=0,
                    relief='flat'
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
                  ('active', COLORS['bg_hover'])
              ],
              relief=[
                  ('active', 'flat')
              ]
              )

    # ===== SCROLLBAR STYLES =====
    style.configure('TScrollbar',
                    background=COLORS['bg_light'],
                    troughcolor=COLORS['bg_dark'],
                    borderwidth=0,
                    arrowsize=0,
                    width=10
                    )

    style.map('TScrollbar',
              background=[
                  ('active', COLORS['border_light']),
                  ('pressed', COLORS['accent_primary'])
              ]
              )

    # Vertical Scrollbar
    style.configure('Vertical.TScrollbar',
                    background=COLORS['border'],
                    troughcolor=COLORS['bg_medium'],
                    width=8,
                    arrowsize=0
                    )

    # Horizontal Scrollbar
    style.configure('Horizontal.TScrollbar',
                    background=COLORS['border'],
                    troughcolor=COLORS['bg_medium'],
                    width=8,
                    arrowsize=0
                    )

    # ===== LABELFRAME STYLES =====
    style.configure('TLabelframe',
                    background=COLORS['bg_card'],
                    foreground=COLORS['text_primary'],
                    borderwidth=1,
                    relief='flat',
                    bordercolor=COLORS['border']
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
                    indicatorsize=16,
                    indicatormargin=8
                    )

    style.map('TRadiobutton',
              background=[
                  ('active', COLORS['bg_dark'])
              ],
              indicatorcolor=[
                  ('selected', COLORS['accent_primary']),
                  ('!selected', COLORS['border'])
              ]
              )

    # ===== CHECKBUTTON STYLES =====
    style.configure('TCheckbutton',
                    background=COLORS['bg_dark'],
                    foreground=COLORS['text_primary'],
                    font=FONTS['body'],
                    indicatorsize=16,
                    indicatormargin=8
                    )

    style.map('TCheckbutton',
              background=[
                  ('active', COLORS['bg_dark'])
              ],
              indicatorcolor=[
                  ('selected', COLORS['accent_primary']),
                  ('!selected', COLORS['border'])
              ]
              )

    # ===== PROGRESSBAR STYLES =====
    style.configure('TProgressbar',
                    background=COLORS['accent_primary'],
                    troughcolor=COLORS['bg_medium'],
                    borderwidth=0,
                    thickness=6
                    )

    # Colored progress bars
    style.configure('Success.Horizontal.TProgressbar',
                    background=COLORS['accent_success']
                    )

    style.configure('Warning.Horizontal.TProgressbar',
                    background=COLORS['accent_warning']
                    )

    style.configure('Danger.Horizontal.TProgressbar',
                    background=COLORS['accent_danger']
                    )

    # ===== SCALE STYLES =====
    style.configure('TScale',
                    background=COLORS['bg_dark'],
                    troughcolor=COLORS['bg_light'],
                    sliderthickness=16
                    )

    return style


# ==================== CUSTOM WIDGETS ====================

class GlowButton(tk.Canvas):
    """Modern button with glow effect on hover."""

    def __init__(self, parent, text="Button", command=None,
                 bg=None, hover_bg=None, fg=None,
                 width=120, height=40, corner_radius=8,
                 font=None, glow_color=None, **kwargs):
        self.width = width
        self.height = height
        self.corner_radius = corner_radius
        self.command = command
        self.text = text

        # Colors
        self.bg_color = bg or COLORS['accent_primary']
        self.hover_color = hover_bg or COLORS['accent_hover']
        self.fg_color = fg or COLORS['text_primary']
        self.glow_color = glow_color or COLORS['glow_purple']
        self.current_bg = self.bg_color

        # Font
        self.font = font or FONTS['button']

        super().__init__(parent, width=width, height=height,
                         bg=COLORS['bg_dark'], highlightthickness=0, **kwargs)

        self._draw()

        # Bindings
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
        self.bind('<Button-1>', self._on_click)
        self.bind('<ButtonRelease-1>', self._on_release)

        self.configure(cursor='hand2')

    def _draw(self):
        self.delete('all')

        # Draw rounded rectangle
        self._create_rounded_rect(2, 2, self.width - 2, self.height - 2,
                                  self.corner_radius, self.current_bg)

        # Draw text
        self.create_text(self.width / 2, self.height / 2, text=self.text,
                         fill=self.fg_color, font=self.font)

    def _create_rounded_rect(self, x1, y1, x2, y2, r, color):
        """Draw a rounded rectangle."""
        points = [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1,
        ]
        self.create_polygon(points, fill=color, smooth=True)

    def _on_enter(self, event):
        self.current_bg = self.hover_color
        self._draw()

    def _on_leave(self, event):
        self.current_bg = self.bg_color
        self._draw()

    def _on_click(self, event):
        self.current_bg = self.bg_color
        self._draw()

    def _on_release(self, event):
        self.current_bg = self.hover_color
        self._draw()
        if self.command:
            self.command()


class HoverButton(tk.Button):
    """Custom button with smooth hover effects."""

    def __init__(self, parent, **kwargs):
        # Extract custom colors
        self.default_bg = kwargs.pop('bg', COLORS['accent_primary'])
        self.hover_bg = kwargs.pop('hover_bg', COLORS['accent_hover'])
        self.active_bg = kwargs.pop('active_bg', None) or self.default_bg
        self.default_fg = kwargs.pop('fg', COLORS['text_primary'])

        # Default configuration
        kwargs.setdefault('font', FONTS['button'])
        kwargs.setdefault('bd', 0)
        kwargs.setdefault('padx', 20)
        kwargs.setdefault('pady', 10)
        kwargs.setdefault('cursor', 'hand2')
        kwargs.setdefault('activebackground', self.active_bg)
        kwargs.setdefault('activeforeground', self.default_fg)
        kwargs.setdefault('relief', 'flat')
        kwargs.setdefault('highlightthickness', 0)

        super().__init__(parent, bg=self.default_bg, fg=self.default_fg, **kwargs)

        # Bind hover events
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)

    def _on_enter(self, event):
        self.configure(bg=self.hover_bg)

    def _on_leave(self, event):
        self.configure(bg=self.default_bg)

    def update_colors(self, bg=None, hover_bg=None, fg=None):
        """Update button colors dynamically."""
        if bg:
            self.default_bg = bg
            self.configure(bg=bg)
        if hover_bg:
            self.hover_bg = hover_bg
        if fg:
            self.default_fg = fg
            self.configure(fg=fg)


class IconButton(tk.Button):
    """Icon-only button with circular hover effect."""

    def __init__(self, parent, icon="●", **kwargs):
        self.default_bg = kwargs.pop('bg', COLORS['bg_dark'])
        self.hover_bg = kwargs.pop('hover_bg', COLORS['bg_hover'])

        kwargs.setdefault('font', FONTS['icon'])
        kwargs.setdefault('bd', 0)
        kwargs.setdefault('padx', 10)
        kwargs.setdefault('pady', 8)
        kwargs.setdefault('cursor', 'hand2')
        kwargs.setdefault('relief', 'flat')
        kwargs.setdefault('highlightthickness', 0)
        kwargs.setdefault('fg', COLORS['text_secondary'])
        kwargs.setdefault('activebackground', self.hover_bg)
        kwargs.setdefault('activeforeground', COLORS['text_primary'])

        super().__init__(parent, text=icon, bg=self.default_bg, **kwargs)

        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)

    def _on_enter(self, event):
        self.configure(bg=self.hover_bg, fg=COLORS['text_primary'])

    def _on_leave(self, event):
        self.configure(bg=self.default_bg, fg=COLORS['text_secondary'])


class ModernEntry(tk.Entry):
    """Custom entry with modern styling and placeholder support."""

    def __init__(self, parent, placeholder='', **kwargs):
        self.placeholder = placeholder
        self.placeholder_color = COLORS['input_placeholder']
        self.default_fg = kwargs.pop('fg', COLORS['input_fg'])
        self.focus_bg = kwargs.pop('focus_bg', COLORS['input_bg_focus'])
        self.normal_bg = kwargs.pop('bg', COLORS['input_bg'])

        kwargs.setdefault('font', FONTS['input'])
        kwargs.setdefault('bd', 0)
        kwargs.setdefault('insertbackground', COLORS['accent_primary'])
        kwargs.setdefault('insertwidth', 2)
        kwargs.setdefault('highlightthickness', 2)
        kwargs.setdefault('highlightbackground', COLORS['border'])
        kwargs.setdefault('highlightcolor', COLORS['accent_primary'])
        kwargs.setdefault('selectbackground', COLORS['accent_primary'])
        kwargs.setdefault('selectforeground', COLORS['text_primary'])

        super().__init__(parent, bg=self.normal_bg, fg=self.default_fg, **kwargs)

        self.configure(relief='flat')

        # Placeholder functionality
        if placeholder:
            self._add_placeholder()
            self.bind('<FocusIn>', self._on_focus_in)
            self.bind('<FocusOut>', self._on_focus_out)
        else:
            self.bind('<FocusIn>', self._simple_focus_in)
            self.bind('<FocusOut>', self._simple_focus_out)

    def _add_placeholder(self):
        if not self.get():
            self.insert(0, self.placeholder)
            self.configure(fg=self.placeholder_color)

    def _on_focus_in(self, event):
        self.configure(bg=self.focus_bg)
        if self.get() == self.placeholder:
            self.delete(0, tk.END)
            self.configure(fg=self.default_fg)

    def _on_focus_out(self, event):
        self.configure(bg=self.normal_bg)
        if not self.get():
            self._add_placeholder()

    def _simple_focus_in(self, event):
        self.configure(bg=self.focus_bg)

    def _simple_focus_out(self, event):
        self.configure(bg=self.normal_bg)

    def get_value(self):
        """Get value, ignoring placeholder."""
        value = self.get()
        return '' if value == self.placeholder else value

    def set_value(self, value):
        """Set value and handle placeholder."""
        self.delete(0, tk.END)
        if value:
            self.configure(fg=self.default_fg)
            self.insert(0, value)
        elif self.placeholder:
            self._add_placeholder()


class ModernPasswordEntry(ModernEntry):
    """Password entry with show/hide toggle."""

    def __init__(self, parent, **kwargs):
        self._show_char = kwargs.pop('show', '●')
        super().__init__(parent, **kwargs)
        self.show_password = False
        self.configure(show=self._show_char)

    def toggle_visibility(self):
        self.show_password = not self.show_password
        self.configure(show='' if self.show_password else self._show_char)
        return self.show_password


class CardFrame(tk.Frame):
    """Modern card-style frame with subtle border."""

    def __init__(self, parent, **kwargs):
        # Extract custom options
        self.hover_effect = kwargs.pop('hover_effect', False)

        kwargs.setdefault('bg', COLORS['bg_card'])
        kwargs.setdefault('highlightthickness', 1)
        kwargs.setdefault('highlightbackground', COLORS['border'])
        kwargs.setdefault('highlightcolor', COLORS['border'])

        # Padding
        padx = kwargs.pop('padx', 20)
        pady = kwargs.pop('pady', 20)

        super().__init__(parent, **kwargs)

        # Inner frame for padding
        self.inner = tk.Frame(self, bg=kwargs.get('bg', COLORS['bg_card']))
        self.inner.pack(fill='both', expand=True, padx=padx, pady=pady)

        if self.hover_effect:
            self.bind('<Enter>', self._on_enter)
            self.bind('<Leave>', self._on_leave)

    def _on_enter(self, event):
        self.configure(highlightbackground=COLORS['accent_primary'])

    def _on_leave(self, event):
        self.configure(highlightbackground=COLORS['border'])


class GlassFrame(tk.Frame):
    """Glassmorphism-inspired frame with gradient effect."""

    def __init__(self, parent, **kwargs):
        kwargs.setdefault('bg', COLORS['bg_card'])
        kwargs.setdefault('highlightthickness', 1)
        kwargs.setdefault('highlightbackground', COLORS['border'])

        super().__init__(parent, **kwargs)


class SectionHeader(tk.Frame):
    """Styled section header with icon and title."""

    def __init__(self, parent, title, icon="", subtitle="", **kwargs):
        bg = kwargs.pop('bg', COLORS['bg_dark'])
        super().__init__(parent, bg=bg, **kwargs)

        # Title row
        title_row = tk.Frame(self, bg=bg)
        title_row.pack(fill='x')

        if icon:
            tk.Label(
                title_row,
                text=icon,
                font=FONTS['icon_large'],
                bg=bg,
                fg=COLORS['accent_primary']
            ).pack(side='left', padx=(0, 10))

        tk.Label(
            title_row,
            text=title,
            font=FONTS['heading_medium'],
            bg=bg,
            fg=COLORS['text_primary']
        ).pack(side='left')

        if subtitle:
            tk.Label(
                title_row,
                text=subtitle,
                font=FONTS['small'],
                bg=bg,
                fg=COLORS['text_muted']
            ).pack(side='left', padx=(15, 0))


class Badge(tk.Label):
    """Small badge/pill for status indicators."""

    VARIANTS = {
        'default': (COLORS['bg_light'], COLORS['text_primary']),
        'primary': (COLORS['accent_primary'], COLORS['text_primary']),
        'success': (COLORS['accent_success'], COLORS['text_primary']),
        'warning': (COLORS['accent_warning'], COLORS['text_dark']),
        'danger': (COLORS['accent_danger'], COLORS['text_primary']),
        'info': (COLORS['accent_info'], COLORS['text_primary']),
    }

    def __init__(self, parent, text, variant='default', **kwargs):
        bg, fg = self.VARIANTS.get(variant, self.VARIANTS['default'])

        kwargs.setdefault('font', FONTS['tiny'])
        kwargs.setdefault('padx', 8)
        kwargs.setdefault('pady', 2)

        super().__init__(parent, text=text, bg=bg, fg=fg, **kwargs)


class StatusDot(tk.Canvas):
    """Small status indicator dot."""

    def __init__(self, parent, status='offline', size=10, **kwargs):
        super().__init__(parent, width=size, height=size,
                         highlightthickness=0, **kwargs)

        self.size = size
        self.set_status(status)

    def set_status(self, status):
        colors = {
            'online': COLORS['status_online'],
            'offline': COLORS['status_offline'],
            'busy': COLORS['status_busy'],
            'error': COLORS['status_error'],
        }
        color = colors.get(status, COLORS['status_offline'])

        self.delete('all')
        self.create_oval(1, 1, self.size - 1, self.size - 1, fill=color, outline='')


class Tooltip:
    """Modern tooltip that appears on hover."""

    def __init__(self, widget, text, delay=500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.after_id = None

        widget.bind('<Enter>', self._schedule_show)
        widget.bind('<Leave>', self._hide)
        widget.bind('<Button-1>', self._hide)

    def _schedule_show(self, event):
        self._cancel()
        self.after_id = self.widget.after(self.delay, self._show)

    def _cancel(self):
        if self.after_id:
            self.widget.after_cancel(self.after_id)
            self.after_id = None

    def _show(self):
        if self.tooltip_window:
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")

        # Tooltip styling
        frame = tk.Frame(tw, bg=COLORS['bg_light'],
                         highlightthickness=1,
                         highlightbackground=COLORS['border'])
        frame.pack()

        label = tk.Label(frame, text=self.text,
                         bg=COLORS['bg_light'],
                         fg=COLORS['text_primary'],
                         font=FONTS['small'],
                         padx=8, pady=4)
        label.pack()

    def _hide(self, event=None):
        self._cancel()
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None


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
    kwargs.setdefault('padx', 15)
    kwargs.setdefault('pady', 15)
    kwargs.setdefault('insertbackground', COLORS['accent_primary'])
    kwargs.setdefault('insertwidth', 2)
    kwargs.setdefault('selectbackground', COLORS['accent_primary'])
    kwargs.setdefault('selectforeground', COLORS['text_primary'])
    kwargs.setdefault('highlightthickness', 1)
    kwargs.setdefault('highlightbackground', COLORS['border'])
    kwargs.setdefault('highlightcolor', COLORS['accent_primary'])
    kwargs.setdefault('wrap', 'word')

    return tk.Text(parent, **kwargs)


def configure_treeview_tags(treeview):
    """Configure common treeview tags for status colors."""
    treeview.tag_configure('pending',
                           background=COLORS['accent_warning'],
                           foreground=COLORS['text_dark'])
    treeview.tag_configure('confirmed',
                           background=COLORS['accent_success'],
                           foreground=COLORS['text_primary'])
    treeview.tag_configure('low_stock',
                           background=COLORS['accent_danger'],
                           foreground=COLORS['text_primary'])
    treeview.tag_configure('alt',
                           background=COLORS['table_alt'])
    treeview.tag_configure('selected_row',
                           background=COLORS['accent_primary'],
                           foreground=COLORS['text_primary'])


def create_separator(parent, orientation='horizontal', **kwargs):
    """Create a styled separator line."""
    if orientation == 'horizontal':
        sep = tk.Frame(parent, height=1, bg=COLORS['border'], **kwargs)
    else:
        sep = tk.Frame(parent, width=1, bg=COLORS['border'], **kwargs)
    return sep


def create_divider_with_text(parent, text="", **kwargs):
    """Create a divider line with centered text."""
    bg = kwargs.pop('bg', COLORS['bg_dark'])
    frame = tk.Frame(parent, bg=bg, **kwargs)

    # Left line
    tk.Frame(frame, bg=COLORS['border'], height=1).pack(side='left', fill='x', expand=True)

    if text:
        tk.Label(
            frame,
            text=f"  {text}  ",
            font=FONTS['small'],
            bg=bg,
            fg=COLORS['text_muted']
        ).pack(side='left')

    # Right line
    tk.Frame(frame, bg=COLORS['border'], height=1).pack(side='left', fill='x', expand=True)

    return frame


def apply_hover_effect(widget, hover_bg=None, normal_bg=None):
    """Apply hover effect to any widget."""
    normal_bg = normal_bg or widget.cget('bg')
    hover_bg = hover_bg or COLORS['bg_hover']

    def on_enter(e):
        widget.configure(bg=hover_bg)

    def on_leave(e):
        widget.configure(bg=normal_bg)

    widget.bind('<Enter>', on_enter)
    widget.bind('<Leave>', on_leave)


# ==================== ANIMATION UTILITIES ====================

class FadeAnimation:
    """Simple fade animation helper."""

    @staticmethod
    def fade_in(widget, duration=200, steps=10):
        """Fade in a widget (requires wm_attributes support)."""
        try:
            root = widget.winfo_toplevel()
            alpha_step = 1.0 / steps
            delay = duration // steps

            def step(current_alpha):
                if current_alpha < 1.0:
                    root.wm_attributes('-alpha', current_alpha)
                    widget.after(delay, lambda: step(current_alpha + alpha_step))
                else:
                    root.wm_attributes('-alpha', 1.0)

            root.wm_attributes('-alpha', 0.0)
            step(0.0)
        except:
            pass  # Silently fail if not supported


class PulseAnimation:
    """Pulse animation for attention-grabbing elements."""

    def __init__(self, widget, color1, color2, interval=500):
        self.widget = widget
        self.color1 = color1
        self.color2 = color2
        self.interval = interval
        self.running = False
        self.current_color = color1

    def start(self):
        self.running = True
        self._pulse()

    def stop(self):
        self.running = False
        self.widget.configure(bg=self.color1)

    def _pulse(self):
        if not self.running:
            return

        self.current_color = self.color2 if self.current_color == self.color1 else self.color1
        self.widget.configure(bg=self.current_color)
        self.widget.after(self.interval, self._pulse)