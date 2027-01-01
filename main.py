import tkinter
import math
import tkinter.font as tkfont

button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
    ["C"]
]

right_symbols = ["/", "*", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_grey = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"


window = tkinter.Tk() #create window
window.title("Calculator") #set title
window.resizable(True, True) #disable resizing

frame = tkinter.Frame(window, bg=color_black)
display_font = tkfont.Font(family="Arial", size=30)
label = tkinter.Label(frame, text="0", anchor="e", bg=color_black, fg=color_white, padx=24, font=display_font, width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="nsew")

def fit_display():
    text = str(label["text"])
    available_width = label.winfo_width() - 48

    size = 30
    display_font.configure(size=size)

    while size > 12 and display_font.measure(text) > available_width:
        size -= 1
        display_font.configure(size=size)
    if display_font.measure(text) > available_width:
        try:
            number = float(text)
        except ValueError:
            label["text"] = "Error"
        else:
            if math.isfinite(number):
                label["text"] = f"{number:.12g}"
            else:
                label["text"] = "Error"
for row in range(row_count):
    for column, value in enumerate(button_values[row]):
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_click(value))
        if value in top_symbols:
            button.configure(bg=color_light_gray, fg=color_black)
        elif value in  right_symbols:
            button.configure(bg=color_orange, fg=color_white)
        else:
            button.configure(bg=color_dark_grey, fg=color_white)

        if value == "C":
            button.grid(row=row+1, column=0, columnspan=column_count, sticky="ew")
        else:
            button.grid(row=row+1, column=column)

frame.pack(expand=True, fill="both")

A = 0
operator = None
B = None

def all_clear():
    global A, B, operator
    A = 0
    B = None
    operator = None

def remove_zero_decimal(num):
    if not math.isfinite(num):
        return "Error"
    if num % 1 == 0:
        return str(int(num))
    return str(num)

def button_click(value):
    global right_symbols, top_symbols, A, B, operator

    if value == "C":
        if label["text"] == "Error":
            all_clear()
        B = None
        label["text"] = "0"
        fit_display()
        return

    # An invalid result is not a number. Start fresh only on numeric input.
    if label["text"] == "Error":
        all_clear()
        if value not in "0123456789." and value != "AC":
            return

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "*":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "/":
                    if numB == 0:
                        label["text"] = "Error"
                    else:
                        label["text"] = remove_zero_decimal(numA / numB)
                all_clear()

        elif value in "+-*/":
            if operator is None:
                A = label["text"]
            else:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    A = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    A = remove_zero_decimal(numA - numB)
                elif operator == "*":
                    A = remove_zero_decimal(numA * numB)
                elif operator == "/":
                    if numB == 0:
                        label["text"] = "Error"
                        A = 0
                        operator = None
                        return
                    else:
                        A = remove_zero_decimal(numA / numB)

            label["text"] = "0"

            operator = value

    elif value in top_symbols:
        if value == "AC":
            all_clear()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)
    elif value == "√":
        number = float(label["text"])
        if number < 0:
            label["text"] = "Error"
        else:
            label["text"] = remove_zero_decimal(math.sqrt(number))
    else:
        needs_new_entry = (
            label["text"] == "Error"
            or "e" in label["text"].lower()
            or label["text"] in ("inf", "-inf", "nan")
        )

        if value == ".":
            if needs_new_entry:
                label["text"] = "0."
            elif "." not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0" or needs_new_entry:
                label["text"] = value
            else:
                label["text"] += value
    fit_display()
        
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop() 

