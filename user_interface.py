import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import store

storage = store.Store()

class RealTimePlotter:
    def __init__(self, root):
        self.root = root
        self.root.title("Temperature Data Stream")
        self.history_size = 60
        
        # 1. Setup Matplotlib Figure
        self.fig, self.ax = plt.subplots(figsize=(6, 4), dpi=100)
        self.line, = self.ax.plot([], [], markersize=0.1, marker='o', linestyle='-', color='b')
        self.ax.set_title("Sensor Data")
        self.ax.set_xlabel(f"history ({self.history_size} seconds)")
        self.ax.set_ylabel("Temperature (Celcius)")
        
        # 2. Integrate Matplotlib with Tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

        # 3. Start the Update Loop
        self.update_plot()
        

    def update_plot(self):
        """Updates the graph without freezing the UI."""
        try:
            data = storage.pull_recent(self.history_size)
        except store.StorageException as e:
            print(f"Error: {e}")
            data = []

        
        if data:
            self.line.set_data(range(len(data)), data)
            self.ax.set_xlim(0, self.history_size - 1)
            
            # Dynamic Y-axis scaling
            if min(data) != max(data):
                self.ax.set_ylim(min(data) - 5, max(data) + 5)
            
            self.canvas.draw()

        # Schedule the next update in 1000ms (1 second)
        self.root.after(1000, self.update_plot)

if __name__ == "__main__":
    root = tk.Tk()
    app = RealTimePlotter(root)
    root.mainloop()
