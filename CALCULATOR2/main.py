import tkinter as tk

# Create window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# Display box
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="solid")
entry.pack(fill="both", ipadx=8, ipady=8, padx=10, pady=10)


# Functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# Buttons frame
frame = tk.Frame(root)
frame.pack()

# Buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+"
]

row = 0
col = 0

for button in buttons:
    def cmd(x=button):
        if x == "C":
            clear()
        elif x == "=":
            equal()
        else:
            click(x)

    tk.Button(frame, text=button, width=5, height=2, font=("Arial", 15),
              command=cmd).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1


# Run app
root.mainloop()