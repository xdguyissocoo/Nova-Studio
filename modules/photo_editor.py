"""Photo Editing Module for Nova Studio.

Image editing and enhancement tools for working with raster graphics.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import os


class PhotoEditorModule:
    """Photo editing module providing image manipulation capabilities."""

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.name = "photo"
        self.original_image = None
        self.current_image = None
        self.history = []  # Undo history
        self.frame = tk.Frame(parent, bg="#f5f7fa")
        self.setup_ui()

    def setup_ui(self):
        """Set up the photo editor user interface."""
        # Toolbar
        toolbar = tk.Frame(self.frame, bg=self.app.colors["bg_secondary"], height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        toolbar.pack_propagate(False)

        # Left toolbar buttons
        left_toolbar = tk.Frame(toolbar, bg=self.app.colors["bg_secondary"])
        left_toolbar.pack(side=tk.LEFT, padx=5, pady=5)

        tk.Button(
            left_toolbar, text="Import Image",
            font=("Segoe UI", 9),
            background=self.app.colors["bg_accent"],
            foreground="white",
            cursor="hand2",
            command=self.import_image
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            left_toolbar, text="Undo\tCtrl+Z",
            font=("Segoe UI", 9),
            cursor="hand2",
            command=self.undo_action
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            left_toolbar, text="Redo\tCtrl+Y",
            font=("Segoe UI", 9),
            cursor="hand2",
            command=self.redo_action
        ).pack(side=tk.LEFT, padx=2)

        # Right toolbar buttons
        right_toolbar = tk.Frame(toolbar, bg=self.app.colors["bg_secondary"])
        right_toolbar.pack(side=tk.RIGHT, padx=5, pady=5)

        tk.Button(
            right_toolbar, text="Enhance",
            font=("Segoe UI", 9),
            cursor="hand2",
            command=self.auto_enhance
        ).pack(side=tk.RIGHT, padx=2)

        tk.Button(
            right_toolbar, text="Filters",
            font=("Segoe UI", 9),
            cursor="hand2",
            command=self.show_filters
        ).pack(side=tk.RIGHT, padx=2)

        # Separator
        tk.Frame(toolbar, width=2, bg=self.app.colors["border"]).pack(
            side=tk.RIGHT, padx=5, fill=tk.Y)

        # Canvas area for image display
        self.canvas_area = tk.Frame(
            self.frame, relief=tk.SUNKEN, borderwidth=1,
            bg=self.app.colors["bg_light"]
        )
        self.canvas_area.pack(fill=tk.BOTH, expand=True, pady=10)

        # Default canvas text
        self.canvas_label = tk.Label(
            self.canvas_area,
            text="No image loaded\nClick 'Import Image' to begin",
            bg=self.app.colors["bg_light"],
            fg=self.app.colors["fg_secondary"],
            font=("Segoe UI", 11),
            justify=tk.CENTER
        )
        self.canvas_label.pack(expand=True)

        # Controls panel
        controls = tk.LabelFrame(
            self.frame, text="Adjustments",
            font=("Segoe UI", 10, "bold"),
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_primary"]
        )
        controls.pack(fill=tk.X, padx=10, pady=5)

        # Brightness control
        tk.Label(controls, text="Brightness:",
                 bg=self.app.colors["bg_primary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.brightness_scale = tk.Scale(
            controls, from_=-100, to=100, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            highlightthickness=0, troughcolor=self.app.colors["bg_primary"],
            command=self.apply_brightness
        )
        self.brightness_scale.set(0)
        self.brightness.pack = self.brightness_scale.pack  # fix
        self.brightness_scale.pack(fill=tk.X, pady=2)

        # Contrast control
        tk.Label(controls, text="Contrast:",
                 bg=self.app.colors["bg_primary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.contrast_scale = tk.Scale(
            controls, from_=0, to=200, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            highlightthickness=0, troughcolor=self.app.colors["bg_primary"],
            command=self.apply_contrast
        )
        self.contrast_scale.set(100)
        self.contrast_scale.pack(fill=tk.X, pady=2)

        # Saturation control
        tk.Label(controls, text="Saturation:",
                 bg=self.app.colors["bg_primary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.saturation_scale = tk.Scale(
            controls, from_=0, to=200, orient=tk.HORIZONTAL,
            length=200, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            highlightthickness=0, troughcolor=self.app.colors["bg_primary"],
            command=self.apply_saturation
        )
        self.saturation_scale.set(100)
        self.saturation_scale.pack(fill=tk.X, pady=2)

        # Export button
        btn_bar = tk.Frame(self.frame, bg=self.app.colors["bg_primary"])
        btn_bar.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(
            btn_bar, text="Export Image...",
            font=("Segoe UI", 9, "bold"),
            background=self.app.colors["bg_accent"],
            foreground="white",
            cursor="hand2",
            command=self.export_image
        ).pack(side=tk.RIGHT)

    def import_image(self):
        """Import an image file."""
        filepath = filedialog.askopenfilename(
            title="Import Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )

        if not filepath:
            return

        try:
            # Save to history before modifying
            self.save_history_state()

            # Load the image
            self.original_image = Image.open(filepath)
            self.current_image = self.original_image.copy()

            # Update display
            self.display_image(self.current_image)

            # Update filename in status
            filename = os.path.basename(filepath)
            self.app.status_bar.config(
                text=f"Loaded: {filename} ({self.current_image.size[0]}x{self.current_image.size[1]})"
            )

        except Exception as e:
            messagebox.showerror("Error", f"Failed to import image:\n{str(e)}")

    def display_image(self, image):
        """Display an image on the canvas."""
        # Get canvas dimensions
        canvas_width = self.canvas_area.winfo_width()
        canvas_height = self.canvas_area.winfo_height()

        if canvas_width < 200:
            canvas_width = 800
        if canvas_height < 200:
            canvas_height = 600

        # Resize image to fit canvas while maintaining aspect ratio
        img_ratio = image.width / image.height
        canvas_ratio = canvas_width / canvas_height

        if canvas_ratio >= img_ratio:
            # Fit by width
            new_width = canvas_width
            new_height = int(new_width / img_ratio)
        else:
            # Fit by height
            new_height = canvas_height
            new_width = int(new_height * img_ratio)

        # Resize with high-quality resampling
        resized = image.resize((new_width, new_height), Image.LANCZOS)

        # Convert to PhotoImage for tkinter
        self.photo = tk.PhotoImage(resized)

        # Update canvas label
        self.canvas_label.config(
            image=self.photo,
            text=""
        )
        # Keep reference to prevent garbage collection
        self.canvas_label.image = self.photo

    def save_history_state(self):
        """Save current state to history for undo."""
        if self.current_image:
            # Store a copy in history
            state = self.current_image.copy()
            self.history.append(state)
            # Keep only last 20 states
            if len(self.history) > 20:
                self.history = self.history[-20:]

    def undo_action(self):
        """Undo the last action."""
        if not self.history:
            return

        # Remove current state from future history
        self.history = self.history[:-1]  # Remove current

        if self.history:
            # Get previous state
            previous = self.history.pop()
            self.current_image = previous
            self.display_image(previous)

            # Update history list
            self.app.history = self.history

    def redo_action(self):
        """Redo an undone action."""
        # TODO: Implement redo functionality
        pass

    def auto_enhance(self):
        """Automatically enhance the image."""
        if not self.current_image:
            messagebox.showinfo("Enhance", "Please import an image first.")
            return

        try:
            # Save current state
            self.save_history_state()

            # Apply automatic enhancements
            enhanced = self.current_image.copy()

            # Auto contrast
            enhanced = enhanced.point(
                lambda x: min(255, max(0, 2 * x - 128))
            )

            # Increase saturation slightly
            enhancer = ImageEnhance.Color(enhanced)
            enhanced = enhancer.enhance(1.1)

            self.current_image = enhanced
            self.display_image(enhanced)

            self.app.status_bar.config(text="Auto-enhance applied")
            messagebox.showinfo("Enhance", "Auto-enhance applied successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to enhance image:\n{str(e)}")

    def show_filters(self):
        """Show available filters."""
        if not self.current_image:
            messagebox.showinfo("Filters", "Please import an image first.")
            return

        # Create filter selection dialog
        filter_dialog = tk.Toplevel(self.frame)
        filter_dialog.title("Filters")
        filter_dialog.geometry("300x400")
        filter_dialog.configure(bg=self.app.colors["bg_primary"])
        filter_dialog.transient(self.frame)
        filter_dialog.grab_set()

        tk.Label(
            filter_dialog, text="Available Filters",
            font=("Segoe UI", 12, "bold"),
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_primary"]
        ).pack(pady=15)

        # Filter buttons
        filters = [
            ("Grayscale", self.apply_grayscale),
            ("Sepia", self.apply_sepia),
            ("Blur", self.apply_blur),
            ("Sharpen", self.sharpen_image),
            ("Edge Detect", self.edge_detect),
            ("Emboss", self.emboss_filter),
        ]

        for i, (name, command) in enumerate(filters):
            btn = tk.Button(
                filter_dialog, text=name,
                font=("Segoe UI", 10),
                bg=self.app.colors["bg_secondary"],
                fg=self.app.colors["fg_primary"],
                cursor="hand2",
                width=20,
                command=lambda c=command, d=dialog: [c(), d.destroy()]
            )
            btn.pack(pady=5, fill=tk.X, padx=20)

        # Cancel button
        tk.Button(
            filter_dialog, text="Cancel",
            font=("Segoe UI", 9),
            bg=self.app.colors["border"],
            fg=self.app.colors["fg_primary"],
            cursor="hand2",
            command=filter_dialog.destroy
        ).pack(pady=15)

    def apply_grayscale(self):
        """Apply grayscale filter."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.convert("L")
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Grayscale filter applied")

    def apply_sepia(self):
        """Apply sepia filter."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.convert("RGB")
        # Sepia transformation matrix
        sepia = self.current_image.copy()
        sepia_data = sepia.load()
        width, height = sepia.size

        for y in range(height):
            for x in range(width):
                r, g, b = sepia_data[x, y]
                new_r = int(0.393 * r + 0.769 * g + 0.189 * b)
                new_g = int(0.349 * r + 0.686 * g + 0.168 * b)
                new_b = int(0.272 * r + 0.534 * g + 0.131 * b)
                sepia_data[x, y] = (min(255, new_r), min(255, new_g), min(255, new_b))

        self.current_image = sepia
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Sepia filter applied")

    def apply_blur(self):
        """Apply blur filter."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.BLUR)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Blur filter applied")

    def sharpen_image(self):
        """Sharpen the image."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.SHARPEN)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Sharpen filter applied")

    def edge_detect(self):
        """Detect edges."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.FIND_EDGES)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Edge detection applied")

    def emboss_filter(self):
        """Apply emboss filter."""
        if not self.current_image:
            return
        self.save_history_state()
        self.current_image = self.current_image.filter(ImageFilter.EMBOSS)
        self.display_image(self.current_image)
        self.app.status_bar.config(text="Emboss filter applied")

    def apply_brightness(self, value):
        """Apply brightness adjustment."""
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Brightness(self.current_image)
            factor = float(value) / 100 + 1.0
            self.current_image = enhancer.enhance(factor)
            self.display_image(self.current_image)
        except:
            pass

    def apply_contrast(self, value):
        """Apply contrast adjustment."""
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Contrast(self.current_image)
            factor = float(value) / 100
            self.current_image = enhancer.enhance(factor)
            self.display_image(self.current_image)
        except:
            pass

    def apply_saturation(self, value):
        """Apply saturation adjustment."""
        if not self.current_image:
            return
        try:
            enhancer = ImageEnhance.Color(self.current_image)
            factor = float(value) / 100
            self.current_image = enhancer.enhance(max(factor, 0.1))
            self.display_image(self.current_image)
        except:
            pass

    def export_image(self):
        """Export the current image."""
        if not self.current_image:
            messagebox.showinfo("Export", "No image to export. Import an image first.")
            return

        filepath = filedialog.asksaveasfilename(
            title="Export Image",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("WebP files", "*.webp"),
                ("TIFF files", "*.tiff"),
                ("All files", "*.*")
            ]
        )

        if not filepath:
            return

        try:
            # Determine format from extension
            ext = os.path.splitext(filepath)[1].lower()
            if ext in ('.jpg', '.jpeg'):
                self.current_image.convert("RGB").save(filepath, "JPEG", quality=95)
            elif ext == '.webp':
                self.current_image.save(filepath, "WEBP", quality=95)
            else:
                self.current_image.save(filepath)

            self.app.status_bar.config(text=f"Exported: {os.path.basename(filepath)}")
            messagebox.showinfo("Export Successful",
                                f"Image exported to:\n{filepath}")

        except Exception as e:
            messagebox.showerror("Export Error",
                                f"Failed to export image:\n{str(e)}")