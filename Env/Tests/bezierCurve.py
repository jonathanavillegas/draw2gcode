import tkinter as tk

class BezierCurveDrawer:
    def __init__(self, master):
        self.master = master
        self.master.title("Bézier Curve Drawer")

        self.canvas = tk.Canvas(master, width=600, height=400, bg="white")
        self.canvas.pack()

        self.points = []
        self.canvas.bind("<Button-1>", self.on_click)

    def on_click(self, event):
        self.points.append((event.x, event.y))
        if len(self.points) == 3:
            self.draw_bezier_curve()
            self.points.clear()

    def draw_bezier_curve(self):
        p0, p1, p2 = self.points

        # Draw the curve using line segments
        steps = 100
        prev = p0
        for i in range(1, steps + 1):
            t = i / steps
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
            self.canvas.create_line(prev[0], prev[1], x, y, fill="red", width=2)
            prev = (x, y)

        # Optional: Draw control points
        for pt in self.points:
            self.canvas.create_oval(pt[0]-3, pt[1]-3, pt[0]+3, pt[1]+3, fill="black")

if __name__ == "__main__":
    root = tk.Tk()
    app = BezierCurveDrawer(root)
    root.mainloop()
