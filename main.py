#!/usr/bin/env python3
"""Nova Studio - All-in-one creative productivity suite.

A modular desktop application for creative work, including image editing,
vector graphics, video processing, audio editing, and design tools.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import json
import subprocess
from datetime import datetime

# Ensure modules can be imported when run from the project directory
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    BASE_DIR = sys._MEIPASS
else:
    # Running as script
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Add modules directory to path
if BASE_DIR not in sys.path:
    sys.path.insert(0, os.path.join(BASE_DIR, 'modules'))


# Application configuration
APP_NAME = "Nova Studio"
APP_VERSION = "1.0.0"
WINDOW_GEOMETRY = "1400x900"
APP_AUTHOR = "Nova Studio Team"


class NovaStudioApp:
    """Main application class for Nova Studio creative suite."""

    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry(WINDOW_GEOMETRY)
        self.root.minsize(1200, 700)
        self.root.configure(bg="#f5f7fa")

        # Track open projects
        self.projects = []
        self.current_project = None

        # Setup the user interface
        self.setup_styles()
        self.setup_menu()
        self.setup_main_layout()

        # Initialize module system
        self.modules = self.initialize_modules()
        self.active_module = None

        # Show welcome screen
        self.show_welcome()

    def setup_styles(self):
        """Configure application styles."""
        style = ttk.Style()
        style.theme_use("clam")

        # Color palette
        self.colors = {
            "bg_primary": "#f5f7fa",
            "bg_secondary": "#e4e8ec",
            "bg_accent": "#4a90e2",
            "fg_primary": "#2c3e50",
            "fg_secondary": "#6c757d",
            "fg_light": "#a0aec0",
            "border": "#dfe4e8",
            "success": "#27ae60",
            "warning": "#e67e22",
            "error": "#c0392b",
        }

        style.configure("TFrame", background=self.colors["bg_primary"])
        style.configure("TButton", padding=6, font=("Segoe UI", 10))
        style.configure("TLabel", background=self.colors["bg_primary"], font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), background=self.colors["bg_primary"], foreground=self.colors["fg_primary"])
        style.configure("Module.TButton", font=("Segoe UI", 12, "bold"), padding=14)
        style.configure("Status.TLabel", background=self.colors["bg_primary"], foreground=self.colors["fg_light"], font=("Segoe UI", 9))

    def setup_menu(self):
        """Setup the menu bar."""
        menubar = tk.Menu(self.root, tearoff=0, font=("Segoe UI", 9),
                          bg=self.colors["bg_secondary"], fg=self.colors["fg_primary"])

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        file_menu.add_command(label="New Project\tCtrl+N", command=self.new_project)
        file_menu.add_command(label="Open Project...\tCtrl+O", command=self.open_project)
        file_menu.add_separator()
        file_menu.add_command(label="Import...", command=self.import_resources)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", accelerator="Alt+F4", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # View menu
        view_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        view_menu.add_command(label="Toggle Sidebar", command=self.toggle_sidebar)
        menubar.add_cascade(label="View", menu=view_menu)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0, font=("Segoe UI", 9))
        help_menu.add_command(label="Documentation", command=self.show_documentation)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    def setup_main_layout(self):
        """Setup the main layout with sidebar and content area."""
        # Main container
        self.main_container = ttk.Frame(self.root, style="TFrame")
        self.main_container.pack(fill=tk.BOTH, expand=True)

        # Sidebar
        self.sidebar = ttk.Frame(self.main_container, width=220, style="TFrame")
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=0, pady=0)
        self.sidebar.pack_propagate(False)

        # Content area
        self.content_area = ttk.Frame(self.main_container, style="TFrame")
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header bar
        self.header = ttk.Frame(self.content_area, style="TFrame", height=60)
        self.header.pack(fill=tk.X, pady=(0, 15))
        self.header.pack_propagate(False)

        # Status bar
        self.status_bar = ttk.Label(self.content_area, text="Ready", style="Status.TLabel")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=5)

    def initialize_modules(self):
        """Initialize all available modules."""
        # Use imported modules from sys.path
        import importlib

        modules = {}
        module_names = ["photo_editor", "vector_graphics", "video_editor",
                       "audio_editor", "design_tools"]

        for mod_name in module_names:
            try:
                mod = importlib.import_module(mod_name)
                # Get the module class - assume it's the same name without _module suffix
                class_name = mod_name.replace("_", "") + "Module"
                if hasattr(mod, class_name):
                    cls = getattr(mod, class_name)
                    # Instantiate with parent and app
                    instance = cls(self.content_area, self)
                    # Determine key from module filename
                    key = mod_name
                    modules[key] = instance
            except ImportError as e:
                print(f"Warning: Could not import {mod_name}: {e}")

        return modules

    def show_welcome(self):
        """Show the welcome/start screen."""
        # Clear content area
        for widget in self.content_area.winfo_children():
            widget.destroy()

        # Header
        ttk.Label(
            self.header,
            text="🎨 Nova Studio",
            style="Header.TLabel"
        ).pack(side=tk.LEFT)

        ttk.Label(
            self.header,
            text=f"v{APP_VERSION}",
            foreground=self.colors["fg_light"]
        ).pack(side=tk.RIGHT)

        # Welcome frame
        welcome_frame = ttk.Frame(self.content_area, padding=80)
        welcome_frame.pack(expand=True)

        # Title
        ttk.Label(
            welcome_frame,
            text="Welcome to Nova Studio",
            style="Header.TLabel"
        ).pack(pady=(0, 10))

        ttk.Label(
            welcome_frame,
            text="Creative productivity suite with modular tools",
            foreground=self.colors["fg_light"],
            font=("Segoe UI", 12)
        ).pack(pady=(0, 40))

        # Module cards frame
        cards_frame = ttk.Frame(welcome_frame)
        cards_frame.pack()

        # Module definitions with icons and descriptions
        modules_welcome = [
            ("🖼️", "Image Editing", "Retouch, enhance, and manipulate images",
             "Import and edit photos, apply filters, adjust settings"),
            ("✏️", "Vector Graphics", "Create resolution-independent illustrations",
             "Draw shapes, paths, and scalable artwork"),
            ("🎥", "Video Tools", "Edit and process video content",
             "Trim, combine, and enhance video clips"),
            ("🎵", "Audio Editor", "Work with audio tracks and sound",
             "Import, edit, and export audio files"),
            ("🖌️", "Design Tools", "Create layouts and graphics for various media",
             "Posters, social media, presentations, and more"),
        ]

        # Create module buttons as cards
        for i, (icon, title, desc, detail) in enumerate(modules_welcome):
            row = i // 3
            col = i % 3

            card = tk.Frame(
                cards_frame,
                relief=tk.RAISED,
                borderwidth=1,
                background=self.colors["bg_secondary"],
                cursor="hand2"
            )
            card.grid(row=row, column=col, padx=10, pady=10, sticky="ew")

            cards_frame.columnconfigure(i, weight=1)

            # Card content
            card_content = tk.Frame(card, padding=20)
            card_content.pack(fill=tk.BOTH, expand=True)

            tk.Label(
                card_content, text=icon, font=("Segoe UI", 32),
                foreground=self.colors["bg_accent"]
            ).pack(pady=(0, 10))

            tk.Label(
                card_content, text=title, font=("Segoe UI", 14, "bold"),
                foreground=self.colors["fg_primary"]
            ).pack()

            tk.Label(
                card_content, text=desc, foreground=self.colors["fg_secondary"],
                font=("Segoe UI", 9), justify=tk.CENTER
            ).pack(pady=(5, 0))

            tk.Label(
                card_content, text=detail, foreground=self.colors["fg_light"],
                font=("Segoe UI", 8), justify=tk.CENTER
            ).pack()

            # Button to open module
            btn = tk.Button(
                card_content, text="Get Started",
                font=("Segoe UI", 9, "bold"),
                background=self.colors["bg_accent"],
                foreground="white",
                padx=20, pady=5,
                cursor="hand2",
                command=lambda t=title: self.open_module(t)
            )
            btn.pack(pady=10)

        # Configure grid weights
        for i in range(3):
            cards_frame.columnconfigure(i, weight=1)

        # Footer info
        ttk.Label(
            welcome_frame,
            text=f"{APP_NAME} v{APP_VERSION} | Modular design for extensibility",
            foreground=self.colors["fg_light"],
            font=("Segoe UI", 8)
        ).pack(side=tk.BOTTOM, pady=20)

    def open_module(self, module_name):
        """Open a specific module by name."""
        # Hide welcome, show module
        for widget in self.content_area.winfo_children():
            widget.destroy()

        # Header back button
        ttk.Button(
            self.content_area,
            text="← Back to Nova Studio",
            command=self.show_welcome
        ).pack(anchor=tk.W, pady=(0, 15))

        # Module title
        ttk.Label(
            self.content_area,
            text=f"{module_name} Tools",
            style="Header.TLabel"
        ).pack(anchor=tk.W, pady=(0, 15))

        # Get module and show it
        if module_name in self.modules:
            module = self.modules[module_name]
            module.show()
            self.active_module = module
        else:
            ttk.Label(
                self.content_area,
                text=f"Module '{module_name}' is under development",
                foreground=self.colors["fg_light"]
            ).pack(expand=True)

    # --- Project management ---

    def new_project(self):
        """Create a new project."""
        self.status_bar.config(text="Creating new project...")
        if self.active_module and hasattr(self.active_module, 'new_project'):
            self.active_module.new_project()
        else:
            messagebox.showinfo(
                "New Project",
                "New project feature - select a module to get started"
            )
        self.status_bar.config(text="Ready")

    def open_project(self):
        """Open an existing project."""
        filepath = filedialog.askopenfilename(
            title="Open Project",
            filetypes=[
                ("Nova Project", "*.noproj"),
                ("JSON Project", "*.json"),
                ("All files", "*.*")
            ]
        )
        if filepath:
            self.status_bar.config(text=f"Opening: {os.path.basename(filepath)}")
            try:
                with open(filepath, 'r') as f:
                    project_data = json.load(f)
                self.current_project = filepath
                self.status_bar.config(text="Project loaded successfully")
                messagebox.showinfo("Open Project", f"Project opened:\n{os.path.basename(filepath)}")
            except Exception as e:
                self.status_bar.config(text="Error opening project")
                messagebox.showerror("Error", f"Failed to open project:\n{str(e)}")

    def import_resources(self):
        """Import resources/assets."""
        filepath = filedialog.askopenfilename(
            title="Import Resources",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.svg *.webp"),
                ("Video files", "*.mp4 *.avi *.mkv *.mov"),
                ("Audio files", "*.wav *.mp3 *.flac *.ogg"),
                ("All files", "*.*")
            ]
        )
        if filepath:
            self.status_bar.config(text=f"Importing: {os.path.basename(filepath)}")
            messagebox.showinfo(
                "Import Resource",
                f"Resource imported:\n{os.path.basename(filepath)}\n\n"
                "The resource is now available in your project."
            )

    # --- Utility methods ---

    def show_documentation(self):
        """Show documentation."""
        docs = f"""{APP_NAME} v{APP_VERSION}

Documentation:
• Modular architecture with separate tool categories
• File compatibility: PNG, JPEG, SVG, MP4, MOV, WAV, MP3
• Projects saved in native .noproj format
• Cross-platform: Linux, Windows, macOS

For more information, visit:
https://github.com/xdguyissocoo/nova-studio
"""
        messagebox.showinfo("Documentation", docs)

    def show_about(self):
        """Show about dialog."""
        about_text = f"""{APP_NAME} v{APP_VERSION}

A creative productivity suite for modern workflows.

• Modular design with extensible tool system
• Cross-platform compatibility (Linux, Windows, macOS)
• Native file format support
• Open source under MIT License

© 2026 {APP_AUTHOR}

Source code: https://github.com/xdguyissocoo/nova-studio"""
        messagebox.showinfo("About", about_text)


def main():
    """Entry point for Nova Studio."""
    root = tk.Tk()
    app = NovaStudioApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()