from tkinter import *
# create a window

window = Tk()
window.title("Event Handler")  
window.geometry("100x100")

# event handler

def handle_keypress(event):
    """Print the character associated to the key pressed."""
    print(event.char)

# Bind keypress event to the handle_keypress()
window.bind("<KeyPress>", handle_keypress)

def handle_mouse_click(event):
    print("\nThe button was clicked!")

button = Button(window, text="Click Me!")
button.pack()
button.bind("<Button-1>", handle_mouse_click)
window.mainloop()