
import tkinter as tk

# Main window
root = tk.Tk()
root.title("python Calculator")
root.geometry("360x540")
root.resizable(False, False)
root.configure(bg="#151522")

expression = ""

# Display
display = tk.Entry(
    root,
    font=("Arial", 28),
    bg="#222233",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.pack(fill="x", padx=20, pady=(35, 25), ipady=20)

# Functions
def click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def delete():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except ZeroDivisionError:
        clear()
        display.insert(0, "Cannot divide by zero")
    except Exception:
        clear()
        display.insert(0, "Invalid Expression")

# Button frame
frame = tk.Frame(root, bg="#151522")
frame.pack(padx=15, fill="both", expand=True)

buttons = [
    ["AC", "DEL", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

for r, row in enumerate(buttons):
    for c, char in enumerate(row):

        if char == "=":
            command = calculate
            color = "#8B5CF6"
        elif char == "AC":
            command = clear
            color = "#EF4444"
        elif char == "DEL":
            command = delete
            color = "#374151"
        else:
            command = lambda x=char: click(x)
            color = "#29293D" if char.isdigit() or char == "." else "#41415A"

        button = tk.Button(
            frame,
            text=char,
            font=("Arial", 17, "bold"),
            bg=color,
            fg="white",
            activebackground="#A78BFA",
            activeforeground="white",
            bd=0,
            relief="flat",
            command=command,
            cursor="hand2"
        )

        button.grid(
            row=r,
            column=c,
            padx=5,
            pady=6,
            sticky="nsew",
            ipadx=5,
            ipady=15
        )

for i in range(5):
    frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

# Footer
footer = tk.Label(
    root,
    text="NOVA CALCULATOR  •  POWERED BY PYTHON",
    font=("Arial", 8),
    bg="#151522",
    fg="#888899"
)
footer.pack(pady=12)

root.mainloop()

