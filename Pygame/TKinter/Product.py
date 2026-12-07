from tkinter import *

# Create the main window
root = Tk()
root.title("Multiplication Calculator")
root.geometry("350x300")

# Function to multiply two numbers
def multiply():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 * num2
    result_label.config(text="Product = " + str(result))

# Heading
heading = Label(root, text="Multiply Two Numbers",
                font=("Arial", 16, "bold"))
heading.pack(pady=15)

# First number
Label(root, text="Enter First Number:").pack()
entry1 = Entry(root)
entry1.pack(pady=5)

# Second number
Label(root, text="Enter Second Number:").pack()
entry2 = Entry(root)
entry2.pack(pady=5)

# Multiply button
Button(root, text="Multiply", command=multiply).pack(pady=15)

# Display result
result_label = Label(root, text="Product = ",
                     font=("Arial", 12, "bold"))
result_label.pack()

# Run the application
root.mainloop()