
from tkinter import *

root = Tk()
root.title("Simple Calculator")
root.geometry("350x450")
root.resizable(False, False)
root.configure(bg="lightblue")

expression = ""

def press(value):
    global expression
    expression += str(value)
    entry.delete(0, END)
    entry.insert(END, expression)

def clear():
    global expression
    expression = ""
    entry.delete(0, END)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, END)
        entry.insert(END, result)
        expression = result
    except ZeroDivisionError:
        entry.delete(0, END)
        entry.insert(END, "Cannot divide by zero")
        expression = ""
    except Exception:
        entry.delete(0, END)
        entry.insert(END, "Error")
        expression = ""

# Heading
Label(root, text="CALCULATOR",
      font=("Arial", 20, "bold"),
      bg="lightblue").pack(pady=10)

# Display
entry = Entry(root, font=("Arial", 20),
              justify="right", bd=5)
entry.pack(fill="x", padx=15, pady=10)

# Buttons
buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+")
]

for row in buttons:
    frame = Frame(root, bg="lightblue")
    frame.pack(expand=True, fill="both")

    for char in row:
        if char == "=":
            btn = Button(frame, text=char,
                         font=("Arial", 16, "bold"),
                         command=calculate,
                         bg="lightgreen")
        else:
            btn = Button(frame, text=char,
                         font=("Arial", 16),
                         command=lambda x=char: press(x))

        btn.pack(side="left", expand=True,
                 fill="both", padx=3, pady=3)

# Clear button
Button(root, text="CLEAR",
       font=("Arial", 15, "bold"),
       bg="tomato", command=clear).pack(
           fill="x", padx=15, pady=10
       )

root.mainloop()
