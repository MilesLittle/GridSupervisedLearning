import tkinter as tk
import random
GRID_WIDTH = 20
GRID_HEIGHT =20
CELL_SIZE = 40
AI_UNITS_COUNT = 5
class GridGUI:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=GRID_WIDTH*CELL_SIZE, height=GRID_HEIGHT*CELL_SIZE)
        self.canvas.pack()
        
        self.cells = {}
        self.player_pos = None
        self.ai_units = set()
        
        self.draw_grid()
        self.spawn_ai_units()
        
        self.canvas.bind("<Button-1>", self.on_click)
        self.update_display()
    def draw_grid(self):
        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                cell_id = self.canvas.create_rectangle(
                    x*CELL_SIZE, y*CELL_SIZE,
                    (x+1)*CELL_SIZE, (y+1)*CELL_SIZE,
                    outline = "black", fill ="white"
                    
                )
                self.cells[(x, y)] = cell_id
                
    def spawn_ai_units(self):
        all_positions = [(x,y) for x in range(GRID_WIDTH) for y in range(GRID_HEIGHT)]
        random.shuffle(all_positions)
        self.ai_units = set(all_positions[:AI_UNITS_COUNT])
                
    def on_click(self, event):
        grid_x = event.x // CELL_SIZE
        grid_y = event.y // CELL_SIZE
        if 0 <= grid_x < GRID_WIDTH and 0 <= grid_y < GRID_HEIGHT:
            pos = (grid_x, grid_y)
            if(pos not in self.ai_units):
                self.player_pos = pos
                self.update_display()
        
    def update_display(self):
        for (x, y), cell_id in self.cells.items():
            self.canvas.itemconfig(cell_id, fill="white")
            
        for pos in self.ai_units: 
            cell_id = self.cells[pos]
            self.canvas.itemconfig(cell_id, fill="red")
            
        if self.player_pos:
            cell_id = self.cells[self.player_pos]
            self.canvas.itemconfig(cell_id, fill="blue")
if __name__ == "__main__":
    root = tk.Tk()
    gui = GridGUI(root)
    root.mainloop()