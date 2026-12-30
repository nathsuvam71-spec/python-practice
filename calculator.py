import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Smart Calculator")
root.geometry("350x500")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

# Calculator display
display = tk.Entry(
    root,
    font=("Arial", 28),
    bg="#313244",
    fg="white",
    justify="right",
    bd=0
)
display.pack(fill="both", padx=15, pady=20, ipady=15)

# Button functions
def click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        expression = display.get()

        # Allow only calculator characters
        allowed = "0123456789+-*/().% "
        if not expression or any(c not in allowed for c in expression):
            raise ValueError("Invalid expression")

        result = eval(expression, {"__builtins__": {}}, {})

        if type(result) not in (int, float, complex):
            raise ValueError("Invalid result")

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Buttons frame
frame = tk.Frame(root, bg="#1e1e2e")
frame.pack(expand=True, fill="both", padx=10, pady=10)

buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "%", "="]
]

for row_index, row in enumerate(buttons):
    for col_index, button in enumerate(row):

        color = "#45475a"

        if button == "=":
            color = "#a6e3a1"
        elif button == "C":
            color = "#f38ba8"
        elif button in ["+", "-", "*", "/"]:
            color = "#89b4fa"

        btn = tk.Button(
            frame,
            text=button,
            font=("Arial", 20, "bold"),
            bg=color,
            fg="#11111b" if button == "=" else "white",
            bd=0,
            cursor="hand2",
            command=lambda b=button: (
                clear() if b == "C"
                else calculate() if b == "="
                else click(b)
            )
        )

        btn.grid(
            row=row_index,
            column=col_index,
            sticky="nsew",
            padx=5,
            pady=5
        )

for i in range(5):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)

# Start app
root.mainloop()