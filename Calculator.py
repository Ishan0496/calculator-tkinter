import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)
root.configure(bg="#222222")      # dark background

expression = ""

display = tk.Entry(
    root,
    font=("Arial", 20, "bold"),   # bold display text too (optional)
    borderwidth=0,
    relief="flat",
    justify="right",
    bg="#333333",
    fg="white"
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=12)

def update_display(value):
    display.delete(0, tk.END)
    display.insert(0, value)

def on_button_click(symbol):
    global expression

    if symbol == "C":
        expression = ""
        update_display("")
    elif symbol == "⌫":
        expression = expression[:-1]
        update_display(expression)
    elif symbol == "=":
        try:
            result = str(eval(expression))
            update_display(result)
            expression = result
        except Exception:
            update_display("Error")
            expression = ""
    elif symbol == "%":
        try:
            if expression:
                value = float(eval(expression))
                value = value / 100.0
                expression = str(value)
                update_display(expression)
        except Exception:
            update_display("Error")
            expression = ""
    elif symbol == "+/-":
        try:
            if expression:
                value = float(eval(expression))
                value = -value
                expression = str(value)
                update_display(expression)
        except Exception:
            update_display("Error")
            expression = ""
    else:
        expression += symbol
        update_display(expression)

def apply_scientific(func_name):
    global expression
    try:
        if expression:
            x = float(eval(expression))

            if func_name == "sin":
                result = math.sin(math.radians(x))
            elif func_name == "cos":
                result = math.cos(math.radians(x))
            elif func_name == "tan":
                result = math.tan(math.radians(x))
            elif func_name == "square":
                result = x ** 2
            elif func_name == "sqrt":
                result = math.sqrt(x)
            elif func_name == "cuberoot":
                result = x ** (1.0 / 3.0)
            elif func_name == "ln":
                result = math.log(x)
            elif func_name == "log10":
                result = math.log10(x)
            else:
                result = x

            expression = str(result)
            update_display(expression)
    except Exception:
        update_display("Error")
        expression = ""

# Colours
digit_bg = "#444444"
digit_fg = "white"
op_bg = "#ff9500"
op_fg = "white"
special_bg = "#555555"
special_fg = "white"

# Smaller, rectangular scientific buttons (BOLD)
sci_button_cfg = {
    "font": ("Arial", 12, "bold"),
    "width": 5,
    "height": 1,
    "borderwidth": 2,
    "relief": "ridge",
    "highlightbackground": "#000000"
}

# Main calculator buttons (BOLD)
main_button_cfg = {
    "font": ("Arial", 16, "bold"),
    "width": 4,
    "height": 1,
    "borderwidth": 2,
    "relief": "ridge",
    "highlightbackground": "#000000"
}

# Scientific buttons
sci_buttons = [
    ("sin",   1, 0, "sin"),
    ("cos",   1, 1, "cos"),
    ("tan",   1, 2, "tan"),
    ("x²",    1, 3, "square"),
    ("2√x",    2, 0, "sqrt"),
    ("3√x",   2, 1, "cuberoot"),
    ("ln",    2, 2, "ln"),
    ("log10", 2, 3, "log10"),
]
for (text, row, col, func_name) in sci_buttons:
    btn = tk.Button(
        root,
        text=text,
        command=lambda f=func_name: apply_scientific(f),
        bg=digit_bg,
        fg=digit_fg,
        **sci_button_cfg
    )
    btn.grid(row=row, column=col, padx=5, pady=3)

# Main calculator buttons
buttons = [
    ("⌫",  3, 0, "special"),
    ("C",  3, 1, "special"),
    ("%",  3, 2, "special"),
    ("/",  3, 3, "op"),

    ("7", 4, 0, "digit"), ("8", 4, 1, "digit"), ("9", 4, 2, "digit"), ("*", 4, 3, "op"),
    ("4", 5, 0, "digit"), ("5", 5, 1, "digit"), ("6", 5, 2, "digit"), ("-", 5, 3, "op"),
    ("1", 6, 0, "digit"), ("2", 6, 1, "digit"), ("3", 6, 2, "digit"), ("+", 6, 3, "op"),

    ("+/-", 7, 0, "special"),
    ("0",   7, 1, "digit"),
    (".",   7, 2, "special"),
    ("=",   7, 3, "special"),
]

for (text, row, col, kind) in buttons:
    if kind == "digit":
        bg = digit_bg
        fg = digit_fg
    elif kind == "op":
        bg = op_bg
        fg = op_fg
    else:
        bg = special_bg
        fg = special_fg

    btn = tk.Button(
        root,
        text=text,
        command=lambda t=text: on_button_click(t),
        bg=bg,
        fg=fg,
        **main_button_cfg
    )
    btn.grid(row=row, column=col, padx=8, pady=6)

root.mainloop()