import tkinter

button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "=", "C"]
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
label = tkinter.Label(frame, text="0", anchor="e", bg=color_black, fg=color_white, padx=24, font=("Arial", 30), width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="nsew")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_click(value))
        if value in top_symbols:
            button.configure(bg=color_light_gray, fg=color_black)
        elif value in  right_symbols:
            button.configure(bg=color_orange, fg=color_white)
        else:
            button.configure(bg=color_dark_grey, fg=color_white)

        button.grid(row=row+1, column=column)

frame.pack(expand=True, fill="both")

A = 0
operator = None
B = None

def button_click(value):
    global right_symbols, top_symbols, A, B, operator

    if value in right_symbols:
        pass
    elif value in top_symbols:
        pass
    else:
        if value == ".":
            pass
        elif value in "0123456789":
            if label["text"] == "0":
               label["text"] = value
            else:
                label["text"] += value

        
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop() 

