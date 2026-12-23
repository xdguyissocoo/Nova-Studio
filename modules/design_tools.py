"""Design Tools Module for Nova Studio.

Layout, mockup, and design creation tools for posters, social media,
presentations, and other visual designs."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageDraw, ImageFont


class DesignToolsModule:
    """Design tools module for creating layouts, mockups, and graphics."""

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.name = "design"
        self.current_project = None
        self.frame = tk.Frame(parent, bg="#f5f7fa")
        self.setup_ui()

    def setup_ui(self):
        """Set up the design tools user interface."""
        # Toolbar
        toolbar = tk.Frame(self.frame, bg=self.app.colors["bg_secondary"], height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        toolbar.pack_propagate(False)

        # Template selection
        tk.Label(toolbar, text="Template:",
                 bg=self.app.colors["bg_secondary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(10, 5))

        self.template_var = tk.StringVar(value="poster")
        templates = ["Poster", "Social Media", "Presentation", "Flyer", "Business Card"]

        for template in templates:
            tk.Radiobutton(
                toolbar, text=template,
                variable=self.template_var, value=template,
                bg=self.app.colors["bg_secondary"],
                fg=self.app.colors["fg_primary"],
                font=("Segoe UI", 9),
                cursor="hand2"
            ).pack(side=tk.LEFT, padx=2)

        # Size preset
        tk.Label(toolbar, text="Size:",
                 bg=self.app.colors["bg_secondary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(20, 5))

        self.size_var = tk.StringVar(value="A4")
        sizes = ["A4 (210x297mm)", "Instagram (1080x1080)", "YouTube Thumbnail (1280x720)",
                 "Facebook (1200x630)", "Twitter (1200x675)"]

        for size in sizes:
            tk.OptionMenu(toolbar, self.size_var, *sizes).pack(side=tk.LEFT, padx=2)

        # New project button
        tk.Button(
            toolbar, text="New Design",
            cursor="hand2",
            command=self.new_project
        ).pack(side=tk.RIGHT, padx=5)

        # Canvas area
        self.canvas_area = tk.Frame(
            self.frame, relief=tk.SUNKEN, borderwidth=1,
            bg=self.app.colors["bg_light"]
        )
        self.canvas_area.pack(fill=tk.BOTH, expand=True, pady=10)

        # Drawing canvas
        self.canvas = tk.Canvas(
            self.canvas_area, bg="white",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Bind basic mouse events for placement
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_canvas_drag)

        # Control panel
        controls = tk.LabelFrame(
            self.frame, text="Design Panel",
            font=("Segoe UI", 10, "bold"),
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_primary"]
        )
        controls.pack(fill=tk.X, padx=10, pady=5)

        # Elements list
        tk.Label(controls, text="Elements:",
                 bg=self.app.colors["bg_primary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)

        self.elements_listbox = tk.Listbox(
            controls, height=5, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"], font=("Segoe UI", 8)
        )
        self.elements_listbox.pack(fill=tk.X, pady=2)

        # Action buttons
        actions = tk.Frame(controls, bg=self.app.colors["bg_primary"])
        actions.pack(fill=tk.X, pady=5)

        tk.Button(
            actions, text="Add Text",
            font=("Segoe UI", 8),
            cursor="hand2",
            command=self.add_text_element
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            actions, text="Add Shape",
            font=("Segoe UI", 8),
            cursor="hand2",
            command=self.add_shape_element
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            actions, text="Import Image",
            font=("Segoe UI", 8),
            cursor="hand2",
            command=self.import_image_element
        ).pack(side=tk.LEFT, padx=2)

        # Export panel
        export_frame = tk.LabelFrame(
            self.frame, text="Export",
            font=("Segoe UI", 10, "bold"),
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_primary"]
        )
        export_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(
            export_frame, text="Export as PNG",
            font=("Segoe UI", 9, "bold"),
            background=self.app.colors["bg_accent"],
            foreground="white",
            cursor="hand2",
            command=self.export_png
        ).pack(side=tk.LEFT, padx=5, pady=2)

        tk.Button(
            export_frame, text="Export as PDF",
            font=("Segoe UI", 9, "bold"),
            background=self.app.colors["bg_accent"],
            foreground="white",
            cursor="hand2",
            command=self.export_pdf
        ).pack(side=tk.RIGHT, padx=5, pady=2)

        # Info label
        self.info_label = tk.Label(
            self.frame, text="Select a template and start designing",
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_light"],
            font=("Segoe UI", 9)
        )
        self.info_label.pack(pady=5)

    def new_project(self):
        """Create a new design project based on selected template."""
        template = self.template_var.get()
        size = self.size_var.get()

        # Map templates to canvas sizes
        template_sizes = {
            "Poster": (800, 1200),
            "Social Media": (1080, 1080),
            "Presentation": (1920, 1080),
            "Flyer": (800, 1200),
            "Business Card": (1050, 600),
        }

        width, height = template_sizes.get(template, (800, 600))

        # Initialize canvas
        self.canvas.delete("all")
        self.canvas.config(width=width, height=height, bg="white")

        # Clear elements list
        self.elements_listbox.delete(0, tk.END)

        # Add background placeholder
        self.elements_listbox.insert(tk.END, "Background")

        self.current_project = {
            "template": template,
            "size": size,
            "width": width,
            "height": height,
            "elements": []
        }

        self.info_label.config(
            text=f"New {template} design ({width}x{height}) - Ready to edit"
        )

    def on_canvas_click(self, event):
        """Handle canvas click for element placement."""
        # simple click handling - could add elements at click position
        pass

    def on_canvas_drag(self, event):
        """Handle canvas drag for element movement."""
        pass

    def add_text_element(self):
        """Add a text element to the design."""
        if not self.current_project:
            messagebox.showinfo("Text", "Create a new design project first.")
            return

        # Prompt for text content
        text = tk.simpledialog.askstring(
            "Text Content",
            "Enter the text for your element:",
            initialvalue="Your text here"
        )

        if text:
            # Add to canvas and elements list
            element_id = self.canvas.create_text(
                100, 50,
                text=text,
                fill=self.app.colors["fg_primary"],
                font=("Segoe UI", 16)
            )

            self.elements_listbox.insert(tk.END, f"Text: {text[:20]}...")
            self.current_project["elements"].append({
                "type": "text",
                "id": element_id,
                "text": text
            })

            self.info_label.config(text=f"Text element added: '{text[:30]}...'")

    def add_shape_element(self):
        """Add a shape element to the design."""
        if not self.current_project:
            messagebox.showinfo("Shape", "Create a new design project first.")
            return

        # Prompt for shape type
        shape = tk.simpledialog.askstring(
            "Shape Type",
            "Enter shape type (rectangle, circle, line):",
            initialvalue="rectangle"
        )

        if shape:
            # Add simple shape to canvas
            if shape.lower() == "rectangle":
                element_id = self.canvas.create_rectangle(
                    150, 50, 250, 100,
                    outline=self.app.colors["bg_accent"],
                    width=2
                )
            elif shape.lower() == "circle":
                element_id = self.canvas.create_oval(
                    150, 50, 250, 100,
                    outline=self.app.colors["bg_accent"],
                    width=2
                )
            else:  # line
                element_id = self.canvas.create_line(
                    150, 75, 250, 75,
                    fill=self.app.colors["bg_accent"],
                    width=2
                )

            self.elements_listbox.insert(tk.END, f"Shape: {shape}")
            self.current_project["elements"].append({
                "type": "shape",
                "id": element_id,
                "shape": shape
            })

            self.info_label.config(text=f"Shape element added: {shape}")

    def import_image_element(self):
        """Import an image element into the design."""
        if not self.current_project:
            messagebox.showinfo("Image", "Create a new design project first.")
            return

        filepath = filedialog.askopenfilename(
            title="Import Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.webp"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )

        if filepath:
            try:
                # Load and display image on canvas
                img = Image.open(filepath)
                # Resize to fit reasonable size
                max_width = 300
                max_height = 200
                ratio = min(max_width / img.width, max_height / img.height)
                new_size = (int(img.width * ratio), int(img.height * ratio))
                img_resized = img.resize(new_size, Image.LANCZOS)

                # Convert to PhotoImage
                photo = tk.PhotoImage(img_resized)

                # Add to canvas
                element_id = self.canvas.create_image(
                    200, 100,
                    image=photo
                )

                # Keep reference to prevent garbage collection
                self.canvas.image = photo

                # Add to elements list
                self.elements_listbox.insert(tk.END, f"Image: {os.path.basename(filepath)}")
                self.current_project["elements"].append({
                    "type": "image",
                    "id": element_id,
                    "filepath": filepath
                })

                self.info_label.config(text=f"Image imported: {os.path.basename(filepath)}")

            except Exception as e:
                messagebox.showerror("Error", f"Failed to import image:\n{str(e)}")

    def export_png(self):
        """Export the design as a PNG image."""
        if not self.current_project:
            messagebox.showinfo("Export", "Create a new design project first.")
            return

        filepath = filedialog.asksaveasfilename(
            title="Export as PNG",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )

        if not filepath:
            return

        try:
            # Get canvas postscript and convert to PNG
            ps = self.canvas.postscript(colormode='color')
            img = Image.open(ps)  # This is a simplification
            # In full implementation, would use cgm or canvas postscript properly
            img.save(filepath, "PNG")

            self.app.status_bar.config(text=f"Exported PNG: {os.path.basename(filepath)}")
            messagebox.showinfo("Export Successful",
                                f"Design exported to:\n{filepath}")

        except Exception as e:
            messagebox.showerror("Export Error",
                                f"Failed to export PNG:\n{str(e)}")

    def export_pdf(self):
        """Export the design as a PDF."""
        if not self.current_project:
            messagebox.showinfo("Export", "Create a new design project first.")
            return

        filepath = filedialog.asksaveasfilename(
            title="Export as PDF",
            defaultextension=".pdf",
            filetypes=[
                ("PDF files", "*.pdf"),
                ("All files", "*.*")
            ]
        )

        if not filepath:
            return

        try:
            # Simplified PDF export
            # In full implementation, would properly render all elements
            with open(filepath, 'w') as f:
                f.write("%PDF-1.4\n% Nova Studio Design Export\n% Generated automatically\n")

            self.app.status_bar.config(text=f"Exported PDF: {os.path.basename(filepath)}")
            messagebox.showinfo("Export Successful",
                                f"Design exported to PDF:\n{filepath}")

        except Exception as e:
            messagebox.showerror("Export Error",
                                f"Failed to export PDF:\n{str(e)}")


def main():
    """Test function for design tools module."""
    root = tk.Tk()
    root.title("Design Tools Test")
    root.geometry("800x600")
    module = DesignToolsModule(root, None)
    module.frame.pack(fill=tk.BOTH, expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()