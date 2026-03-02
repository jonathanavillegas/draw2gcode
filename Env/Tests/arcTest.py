import tkinter as tk
import math

class DirectionalArcDrawer:
    def __init__(self, master):
        self.master = master
        self.master.title("Directional Arc Drawer")

        self.canvas = tk.Canvas(master, width=600, height=400, bg="white")
        self.canvas.pack()

        self.points = []
        self.canvas.bind("<Button-1>", self.on_click)

    def on_click(self, event):
        self.points.append((event.x, event.y))
        if len(self.points) == 2:
            self.draw_directional_arc()
            self.points.clear()

    def draw_directional_arc(self):
        x1, y1 = self.points[0]
        x2, y2 = self.points[1]

        # Create bounding box
        bbox = (x1, y1, x2, y2)

        # Compute start angle based on direction
        dx = x2 - x1
        dy = y2 - y1
        angle = math.degrees(math.atan2(-dy, dx))  # atan2 is y-inverted in tkinter

        start_angle = angle % 360
        extent = 180  # Always draw a half arc for demo

        self.canvas.create_arc(
            bbox,
            start=start_angle,
            extent=extent,
            style=tk.ARC,
            width=2,
            outline="green"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = DirectionalArcDrawer(root)
    root.mainloop()
