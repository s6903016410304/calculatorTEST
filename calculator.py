import tkinter as tk

# ==========================
# Window
# ==========================
window = tk.Tk()
window.title("Modern Calculator")
window.geometry("420x650")
window.configure(bg="#1E1E1E")
window.resizable(False, False)

expression = ""

# ==========================
# Functions
# ==========================
def press(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(0, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

def equal():
    global expression
    try:
        result = str(eval(expression))
        display.delete(0, tk.END)
        display.insert(0, result)
        expression = result
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")
        expression = ""

# ==========================
# Display
# ==========================
display = tk.Entry(
    window,
    font=("Segoe UI", 30, "bold"),
    justify="right",
    bg="white",
    fg="black",
    relief="flat",
    bd=0
)

display.pack(fill="x", padx=20, pady=25, ipady=20)

# ==========================
# Button Frame
# ==========================
frame = tk.Frame(window, bg="#1E1E1E")
frame.pack()

buttons = [
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["C","0","=","+"]
]

for r,row in enumerate(buttons):
    for c,text in enumerate(row):

        bg = "#3A3A3A"
        fg = "white"

        if text == "C":
            bg = "#E53935"
            command = clear

        elif text == "=":
            bg = "#43A047"
            command = equal

        elif text in "+-*/":
            bg = "#4FC3F7"
            fg = "black"
            command = lambda t=text: press(t)

        else:
            command = lambda t=text: press(t)

        btn = tk.Button(
            frame,
            text=text,
            font=("Segoe UI",22,"bold"),
            width=5,
            height=2,
            bg=bg,
            fg=fg,
            bd=0,
            relief="flat",
            activebackground=bg,
            activeforeground=fg,
            cursor="hand2",
            command=command
        )

        btn.grid(row=r,column=c,padx=8,pady=8)

window.mainloop()