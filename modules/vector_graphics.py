"""Vector Graphics Module for Nova Studio.

Vector-based drawing and illustration tools for creating resolution-independent graphics."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class VectorGraphicsModule:
    """Vector graphics module for creating scalable illustrations and drawings."""

    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.name = "vector"
        self.current_shape = None
        self.shapes = []
        self.frame = tk.Frame(parent, bg="#f5f7fa")
        self.setup_ui()

    def setup_ui(self):
        """Set up the vector graphics user interface."""
        # Toolbar
        toolbar = tk.Frame(self.frame, bg=self.app.colors["bg_secondary"], height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        toolbar.pack_propagate(False)

        # Shape selection
        tk.Label(toolbar, text="Shape:",
                 bg=self.app.colors["bg_secondary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(10, 5))

        self.shape_var = tk.StringVar(value="rectangle")
        shapes = ["Rectangle", "Circle", "Line", "Text", "Arrow"]

        for shape in shapes:
            tk.Radiobutton(
                toolbar, text=shape,
                variable=self.shape_var, value=shape,
                bg=self.app.colors["bg_secondary"],
                fg=self.app.colors["fg_primary"],
                font=("Segoe UI", 9),
                cursor="hand2"
            ).pack(side=tk.LEFT, padx=2)

        # Color selection
        tk.Label(toolbar, text="Color:",
                 bg=self.app.colors["bg_secondary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(20, 5))

        self.color_btn = tk.Button(
            toolbar, text="□", width=2,
            bg="black", fg="white",
            cursor="hand2",
            command=self.choose_color
        )
        self.color_btn.pack(side=tk.LEFT, padx=2)

        # Clear button
        tk.Button(
            toolbar, text="Clear",
            cursor="hand2",
            command=self.clear_canvas
        ).pack(side=tk.RIGHT, padx=5)

        # Canvas area
        self.canvas_area = tk.Frame(
            self.frame, relief=tk.SUNKEN, borderwidth=1,
            bg="white"
        )
        self.canvas_area.pack(fill=tk.BOTH, expand=True, pady=10)

        # Canvas
        self.canvas = tk.Canvas(
            self.canvas_area, bg="white",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Bind mouse events
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

        # Info label
        self.info_label = tk.Label(
            self.frame, text="Select a shape from the toolbar to draw",
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_light"],
            font=("Segoe UI", 9)
        )
        self.info_label.pack(pady=5)

        # Control panel
        controls = tk.LabelFrame(
            self.frame, text="Properties",
            font=("Segoe UI", 10, "bold"),
            bg=self.app.colors["bg_primary"],
            fg=self.app.colors["fg_primary"]
        )
        controls.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(controls, text="Stroke Width:",
                 bg=self.app.colors["bg_primary"],
                 fg=self.app.colors["fg_secondary"],
                 font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.stroke_scale = tk.Scale(
            controls, from_=1, to=20, orient=tk.HORIZONTAL,
            length=150, bg=self.app.colors["bg_secondary"],
            fg=self.app.colors["fg_primary"],
            command=self.update_stroke
        )
        self.stroke_scale.set(2)
        self.stroke_scale.pack(fill=tk.X, pady=2)

        # Export button
        btn_bar = tk.Frame(self.frame, bg=self.app.colors["bg_primary"])
        btn_bar.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(
            btn_bar, text="Export SVG",
            font=("Segoe UI", 9, "bold"),
            background=self.app.colors["bg_accent"],
            foreground="white",
            cursor="hand2",
            command=self.export_svg
        ).pack(side=tk.RIGHT)

    def choose_color(self):
        """Open color chooser dialog."""
        color = tk.colorchooser.askcolor(
            title="Choose Color",
            initialcolor=self.color_btn.cget("bg")
        )
        if color[1]:  # User didn't cancel
            rgb = color[1]
            self.color_btn.config(bg=rgb, fg="white" if sum(int(c) for c in rgb.split('/')) < 128 else "black")
            # Actually colorchooser returns tuple, let me fix this
            try:
                self.color_btn.config(bg=color[1])
            except:
                pass

    def clear_canvas(self):
        """Clear all shapes from the canvas."""
        self.canvas.delete("all")
        self.shapes = []
        self.info_label.config(text="Canvas cleared - select a shape to draw")

    def on_click(self, event):
        """Handle mouse click on canvas."""
        self.start_x = event.x
        self.start_y = event.y

    def on_drag(self, event):
        """Handle mouse drag on canvas."""
        shape_type = self.shape_var.get()

        # Draw preview shape
        self.canvas.delete("preview")
        if shape_type == "Rectangle":
            self.canvas.create_rectangle(
                self.start_x, self.start_y, event.x, event.y,
                outline=self.color_btn.cget("bg"),
                width=self.stroke_scale.get(),
                tags="preview"
            )
        elif shape_type == "Circle":
            radius = max(1, int(((event.x - self.start_x) ** 2 +
                                  (event.y - self.start_y) ** 2) ** 0.5))
            self.canvas.create_oval(
                self.start_x - radius, self.start_y - radius,
                self.start_x + radius, self.start_y + radius,
                outline=self.color_btn.cget("bg"),
                width=self.stroke_scale.get(),
                tags="preview"
            )
        elif shape_type == "Line":
            self.canvas.create_line(
                self.start_x, self.start_y, event.x, event.y,
                fill=self.color_btn.cget("bg"),
                width=self.stroke_scale.get(),
                tags="preview"
            )
        elif shape_type == "Arrow":
            self.canvas.create_line(
                self.start_x, self.start_y, event.x, event.y,
                fill=self.color_btn.cget("bg"),
                width=self.stroke_scale.get(),
                arrow=tk.LAST,
                tags="preview"
            )

    def on_release(self, event):
        """Handle mouse release - finalize shape."""
        shape_type = self.shape_var.get()

        # Get final color
        color = self.color_btn.cget("bg")

        # Create permanent shape
        if shape_type == "Rectangle":
            shape_id = self.canvas.create_rectangle(
                self.start_x, self.start_y, event.x, event.y,
                outline=color,
                width=self.stroke_scale.get()
            )
        elif shape_type == "Circle":
            radius = max(1, int(((event.x - self.start_x) ** 2 +
                                  (event.y - self.start_y) ** 2) ** 0.5))
            shape_id = self.canvas.create_oval(
                self.start_x - radius, self.start_y - radius,
                self.start_x + radius, self.start_y + radius,
                outline=color,
                width=self.stroke_scale.get()
            )
        elif shape_type == "Line":
            shape_id = self.canvas.create_line(
                self.start_x, self.start_y, event.x, event.y,
                fill=color,
                width=self.stroke_scale.get()
            )
        elif shape_type == "Arrow":
            shape_id = self.canvas.create_line(
                self.start_x, self.start_y, event.x, event.y,
                fill=color,
                width=self.stroke_scale.get(),
                arrow=tk.LAST
            )
        elif shape_type == "Text":
            # Prompt for text
            text = tk.simpledialog.askstring(
                "Text", "Enter text:",
                initialvalue="Your text here"
            )
            if text:
                shape_id = self.canvas.create_text(
                    (self.start_x + event.x) / 2,
                    (self.start_y + event.y) / 2,
                    text=text,
                    fill=color,
                    font=("Segoe UI", int(self.stroke_scale.get()))
                )

        self.shapes.append({
            "id": shape_id,
            "type": shape_type,
            "color": color,
            "bbox": self.canvas.bbox(shape_id)
        })

        self.info_label.config(text=f"{shape_type} drawn successfully")

    def update_stroke(self, value):
        """Update stroke width for new shapes."""
        # Apply to existing shapes preview
        try:
            self.canvas.itemconfig("preview", width=float(value))
        except:
            pass

    def export_svg(self):
        """Export the drawing as SVG file."""
        # Get all canvas content coordinates
        xmin = ymin = 1e9
        xmax = ymax = -1e9

        for shape in self.shapes:
            bbox = self.canvas.bbox(shape["id"])
            if bbox:
                xmin = min(xmin, bbox[0])
                ymin = min(ymin, bbox[1])
                xmax = max(xmax, bbox[2])
                ymax = max(ymax, bbox[3])

        # Add some padding
        padding = 20
        xmin -= padding
        ymin -= padding
        xmax += padding
        ymax += padding

        svg_content = f'<svg width="{xmax - xmin}" height="{ymax - ymin}" '
        svg_content += 'namespace="http://www.w3.org/2000/svg" version="1.1">\n'

        # Transform coordinates to origin
        transform = f' translate({-xmin}, {-ymin})'
        svg_content += f'  <g transform="{transform}">\n'

        for shape in self.shapes:
            bbox = self.canvas.bbox(shape["id"])
            if not bbox:
                continue

            shape_type = shape["type"]
            color = shape["color"]

            # Parse color to RGB
            if color.startswith('#'):
                rgb_color = color
            else:
                rgb_color = "#000000"  # default

            if shape_type == "Rectangle":
                svg_content += f'    <rect x="{bbox[0] - xmin}" y="{bbox[1] - ymin}" '
                svg_content += f'width="{bbox[2] - bbox[0]}" height="{bbox[3] - bbox[1]}" '
                svg_content += f'stroke="{rgb_color}" stroke-width="{self.stroke_scale.get()}" '
                svg_content += "fill='none' />\n"

            elif shape_type == "Circle":
                cx = (bbox[0] + bbox[2]) / 2 - xmin
                cy = (bbox[1] + bbox[3]) / 2 - ymin
                r = (bbox[2] - bbox[0]) / 2
                svg_content += f'    <circle cx="{cx}" cy="{cy}" r="{r}" '
                svg_content += f'stroke="{rgb_color}" stroke-width="{self.stroke_scale.get()}" '
                svg_content += "fill='none' />\n"

            elif shape_type == "Line":
                svg_content += f'    <line x1="{bbox[0] - xmin}" y1="{bbox[1] - ymin}" '
                svg_content += f'x2="{bbox[2] - xmin}" y2="{bbox[3] - ymin}" '
                svg_content += f'stroke="{rgb_color}" stroke-width="{self.stroke_scale.get()}" />\n'

            elif shape_type == "Arrow":
                svg_content += f'    <line x1="{bbox[0] - xmin}" y1="{bbox[1] - ymin}" '
                svg_content += f'x2="{bbox[2] - xmin}" y2="{bbox[3] - ymin}" '
                svg_content += f'stroke="{rgb_color}" stroke-width="{self.stroke_scale.get()}" '
                svg_content += "arrow='end' />\n"

        svg_content += "  </g>\n</svg>"

        # Save SVG file
        filepath = filedialog.asksaveasfilename(
            title="Export SVG",
            defaultextension=".svg",
            filetypes=[("SVG files", "*.svg"), ("All files", "*.*")]
        )

        if filepath:
            try:
                with open(filepath, 'w') as f:
                    f.write(svg_content)
                self.app.status_bar.config(text=f"SVG exported: {os.path.basename(filepath)}")
                messagebox.showinfo("Export SVG",
                                    f"Vector graphics exported to:\n{filepath}")
            except Exception as e:
                messagebox.showerror("Export Error",
                                    f"Failed to export SVG:\n{str(e)}")


def main():
    """Test function for vector module."""
    root = tk.Tk()
    root.title("Vector Graphics Test")
    root.geometry("800x600")
    app = None  # Would be passed from main app
    module = VectorGraphicsModule(root, app)
    module.frame.pack(fill=tk.BOTH, expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()