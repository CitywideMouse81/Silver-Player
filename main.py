import tkinter as tk
from ui import SilverPlayerUI

def main():
    root = tk.Tk()
    app = SilverPlayerUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
